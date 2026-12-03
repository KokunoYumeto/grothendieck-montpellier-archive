#!/usr/bin/env python3
"""Check actual reading-PDF text/vector ink for non-neutral color."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import fitz


def neutral(color):
    if color is None or len(color) <= 1:
        return True
    values = color[:3]
    # MuPDF's DeviceGray -> RGB conversion can differ by about0.00017
    # between channels. This is renderer conversion roundoff, not chromatic ink.
    return max(values) - min(values) <= 0.001


def audit(path):
    doc = fitz.open(path)
    text_failures, drawing_failures, images = [], [], 0
    chromatic_operators = []
    models = {}
    maximum_text_channel_difference = 0
    maximum_vector_channel_difference = 0.0
    for index, page in enumerate(doc, 1):
        images += len(page.get_images())
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    value = span["color"]
                    rgb = ((value >> 16) & 255, (value >> 8) & 255, value & 255)
                    maximum_text_channel_difference = max(maximum_text_channel_difference, max(rgb)-min(rgb))
                    if max(rgb) - min(rgb) > 1:
                        text_failures.append({"page": index, "rgb": rgb, "text": span["text"]})
        for drawing in page.get_drawings():
            for kind in ("color", "fill"):
                color = drawing.get(kind)
                if color and len(color) >= 3:
                    maximum_vector_channel_difference = max(maximum_vector_channel_difference, max(color[:3])-min(color[:3]))
                if not neutral(color):
                    drawing_failures.append({"page": index, "kind": kind, "color": color})
        # Corroborate the rendered colors with the direct PDF color operators.
        stream = page.read_contents().decode('latin1')
        pattern = r'(?<![\w.])((?:[-+]?(?:\d+(?:\.\d*)?|\.\d+)\s+){1,4})(rg|RG|g|G|k|K)(?!\w)'
        for match in re.finditer(pattern, stream):
            values = [float(value) for value in match[1].split()]
            operator = match[2]
            models[operator] = models.get(operator, 0) + 1
            if operator.lower() == 'rg' and len(values) == 3 and max(values)-min(values) > 1e-7:
                chromatic_operators.append({'page': index, 'operator': operator, 'values': values})
            elif operator.lower() == 'k' and len(values) == 4 and max(values[:3])-min(values[:3]) > 1e-7:
                chromatic_operators.append({'page': index, 'operator': operator, 'values': values})
    return {"pdf": path.name, "pdf_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "pages": len(doc), "nonneutral_text": text_failures,
            "nonneutral_drawings": drawing_failures, "image_objects": images,
            "direct_color_operators": models, "chromatic_direct_operators": chromatic_operators,
            "maximum_text_channel_difference_8bit": maximum_text_channel_difference,
            "maximum_vector_channel_difference": maximum_vector_channel_difference,
            "renderer_tolerance": "One8-bit step for text;0.001 for floating RGB vectors. Direct chromatic color operators are separately rejected.",
            "pass": not text_failures and not drawing_failures and not images and not chromatic_operators}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="+", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    results = [audit(path) for path in args.pdf]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"pdfs": len(results), "passed": sum(r["pass"] for r in results)}))
    if not all(r["pass"] for r in results):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
