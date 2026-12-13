"""Read selected public manuscript pages using authenticated-free HTTP byte ranges.

Scratch-only source extraction, never part of a returned source bundle.
"""
import io
import json
import urllib.request
from pathlib import Path
from pypdf import PdfReader, PdfWriter, PageObject
import fitz

URL = "https://grothendieck.umontpellier.fr/157-2.pdf"
DEST = Path('/tmp/SERIES_BOOK_VI/height_inspection')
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


import hashlib
def sha(data):return hashlib.sha256(data).hexdigest()
for n in (49,50,51,52,413,416,417):
 w=PdfWriter()
 w.add_page(get_one_page(root_pages,n-1))
 p=DEST/f'scan{n}.pdf'
 w.write(p)
 with fitz.open(p) as d:
  d[0].get_pixmap(matrix=fitz.Matrix(1.45,1.45)).save(DEST/f'scan{n}.png')
receipt=dict(url=URL,size=remote.length,pages=root_pages['/Count'],scans=[49,50,51,52,413,416,417],ranges={k:sha(b) for k,b in remote.blocks.items()},extracted={p.name:sha(p.read_bytes()) for p in DEST.glob('scan*')},note="Only selected ranges read; no whole manuscript binary hash.")
(Path(__file__).resolve().parents[1]/'records/height/SCANS_RETRACTIONS.json').write_text(json.dumps(receipt,indent=2))


