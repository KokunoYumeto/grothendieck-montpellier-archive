"""Read one public manuscript page using authenticated-free HTTP byte ranges.

Scratch-only source extraction, never part of a returned source bundle.
"""
import hashlib
import io
import json
import urllib.request
from pathlib import Path
from pypdf import PdfReader, PdfWriter, PageObject
import fitz

URL = "https://grothendieck.umontpellier.fr/157-2.pdf"
DEST = Path("/tmp/SERIES_BOOK_VI/hopf_primary")
DEST.mkdir(exist_ok=True)


class RemotePDF(io.RawIOBase):
    def __init__(self, url, blocksize=262144):
        self.url = url
        self.blocksize = blocksize
        head = urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30)
        self.length = int(head.headers["Content-Length"])
        self.position = 0
        self.blocks = {}

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        self.position = (0 if whence == 0 else self.position if whence == 1 else self.length) + offset
        return self.position

    def read(self, size=-1):
        if size < 0:
            size = self.length - self.position
        end = min(self.length, self.position + size)
        result = bytearray()
        while self.position < end:
            index = self.position // self.blocksize
            start = index * self.blocksize
            stop = min(start + self.blocksize, self.length) - 1
            if index not in self.blocks:
                req = urllib.request.Request(self.url, headers={"Range": f"bytes={start}-{stop}"})
                response = urllib.request.urlopen(req, timeout=30)
                if response.status != 206:
                    raise RuntimeError("Server did not honor requested byte range")
                self.blocks[index] = response.read()
                if len(self.blocks) % 10 == 0:
                    print("range_blocks", len(self.blocks), flush=True)
            count = min(end - self.position, stop + 1 - self.position)
            offset = self.position - start
            result.extend(self.blocks[index][offset:offset + count])
            self.position += count
        return bytes(result)


remote = RemotePDF(URL)
reader = PdfReader(remote, strict=True)
print("reader_ready", flush=True)
writer = PdfWriter()
root_pages = reader.trailer["/Root"]["/Pages"]
print("root_pages", root_pages["/Count"], len(root_pages["/Kids"]), flush=True)


def get_one_page(node, index):
    node = node.get_object()
    if node.get("/Type") == "/Page":
        if index != 0:
            raise IndexError(index)
        page = PageObject(reader, node.indirect_reference)
        page.update(node)
        return page
    children = node["/Kids"]
    # Each child has at least one leaf. Equality forces one leaf per child.
    if len(children) == node["/Count"]:
        return get_one_page(children[index], 0)
    for child in children:
        child = child.get_object()
        count = child.get("/Count", 1)
        if index < count:
            return get_one_page(child, index)
        index -= count
    raise IndexError(index)


the_page = get_one_page(root_pages, 239)
print("page_ready", flush=True)
writer.add_page(the_page)
print("writer_ready", flush=True)
pdf_path = DEST / "157-2_scan240.pdf"
with pdf_path.open("wb") as handle:
    writer.write(handle)
doc = fitz.open(pdf_path)
doc[0].get_pixmap(matrix=fitz.Matrix(1.7, 1.7)).save(DEST / "157-2_scan240.png")
receipt = {
    "source_url": URL,
    "rendered_page_sha256":hashlib.sha256((DEST / "157-2_scan240.png").read_bytes()).hexdigest(),
    "blocks":[[n,hashlib.sha256(v).hexdigest()] for n,v in sorted(remote.blocks.items())],
    "source_size": remote.length,
    "source_pages": root_pages["/Count"],
    "page_index_zero_based": 239,
    "bytes_fetched": sum(map(len, remote.blocks.values())),
    "ranges_fetched": len(remote.blocks),
    "whole_source_sha256": None,
    "whole_source_sha256_reason": "Only selected byte ranges read; no complete byte copy downloaded.",
}
(DEST / "range_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt))

