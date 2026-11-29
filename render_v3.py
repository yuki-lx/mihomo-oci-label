#!/usr/bin/env python3
# v3: no prose, ASCII only; left = source URLs + digests, right = file content w/ highlight
import os
from PIL import Image, ImageDraw, ImageFont

MONO = "/system/fonts/DroidSansMono.ttf"
def mono(sz): return ImageFont.truetype(MONO, sz)

W, H = 1600, 740
BG, CARD, BORDER, CODEBG = "#0d1117", "#161b22", "#26303c", "#0a0e14"
TEXT, DIM, TAG = "#c9d5e3", "#7d8fa3", "#6b7d90"
ACC, BLUE, HILITE = "#f0a500", "#6ea8fe", "#3a2e00"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

f_name = mono(21)
f_small = mono(13)
f_tag = mono(12)
f_url = mono(14)
f_dig = mono(13.5)
f_code = mono(14.5)

def card(x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=CARD, outline=BORDER, width=1)

# header
d.text((40, 26), "metacubex/mihomo:latest", font=f_name, fill="#e6edf5")
chip = "4c2495d705f152897a58eac410350f243835fd01ce2fe44949a571faa824d532"
cw = d.textlength(chip, font=f_small)
d.text((W - 40 - cw, 30), chip, font=f_small, fill=DIM)
d.line([40, 70, W - 40, 70], fill="#1e2731", width=1)

# ---------------- left ----------------
LX0, LY0, LX1, LY1 = 40, 92, 690, 700
card(LX0, LY0, LX1, LY1)
x = LX0 + 24

def tag(y, t):
    d.text((x, y), t, font=f_tag, fill=TAG)

tag(114, "SOURCE  registry-1.docker.io")

y = 142
d.text((x, y), "GET https://registry-1.docker.io/v2/metacubex/mihomo/", font=f_url, fill=TEXT); y += 25
d.text((x + 24, y), "manifests/latest", font=f_url, fill=TEXT); y += 25
d.text((x, y), "  HTTP/2 200  application/vnd.oci.image.index.v1+json", font=f_small, fill=DIM); y += 24
d.text((x, y), "  docker-content-digest", font=f_small, fill=DIM); y += 22
d.text((x, y), "  4c2495d705f152897a58eac410350f243835fd01ce2fe44949a571faa824d532", font=f_dig, fill=ACC); y += 30

d.text((x, y), "GET https://registry-1.docker.io/v2/metacubex/mihomo/", font=f_url, fill=TEXT); y += 25
d.text((x + 24, y), "blobs/sha256/", font=f_url, fill=TEXT); y += 24
d.text((x + 24, y), "a63b61283552f01803dbc6045a21773d3721e1634907b76231387f2fee800a4b", font=f_dig, fill=TEXT); y += 24
d.text((x, y), "  307  -> production.cloudfront.docker.com/registry-v2/...", font=f_small, fill=DIM); y += 22
d.text((x, y), "  200  2,356 bytes", font=f_small, fill=DIM); y += 22
d.text((x, y), "  sha256  a63b61283552f01803dbc6045a21773d3721e1634907b76231387f2fee800a4b", font=f_dig, fill=ACC)

tag(430, "LOCAL  VM 127.0.0.1")
y = 458
d.text((x, y), "/var/lib/containerd/io.containerd.content.v1.content/", font=f_url, fill=TEXT); y += 25
d.text((x + 24, y), "blobs/sha256/", font=f_url, fill=DIM); y += 25
d.text((x + 24, y), "a63b61283552f01803dbc6045a21773d3721e1634907b76231387f2fee800a4b", font=f_dig, fill=TEXT); y += 30
d.text((x, y), "2,356 bytes    0 newlines", font=f_small, fill=DIM)

tag(600, "CHAIN")
y = 628
for ln in ["index    4c2495d705f1…", "manifest faa8b18e340f…", "config   a63b6128…"]:
    d.text((x, y), ln, font=f_small, fill=DIM)
    y += 22

# ---------------- right ----------------
RX0, RY0, RX1, RY1 = 722, 92, 1560, 700
card(RX0, RY0, RX1, RY1)
rx = RX0 + 24
rw = RX1 - rx - 24

d.text((rx, 114), "a63b61283552f01803dbc6045a21773d3721e1634907b76231387f2fee800a4b", font=f_small, fill=DIM)
d.text((rx, 136), "2,356 bytes   1 line   offset 303 (0x12F)", font=f_small, fill=TAG)

code_top = 172
code_lines = [
    ('{', None),
    ('  "created": "2026-11-11T07:02:16Z",', None),
    ('  "config": {', None),
    ('    "Labels": {', None),
    ('      "org.opencontainers.image.created":', '"2026-11-11T07:01:19.568Z",'),
    ('      "org.opencontainers.image.description":', '"A simple Python'),
    ('        Pydantic model for Honkai: Star Rail parsed data from the Mihomo API.",', None),
    ('      "org.opencontainers.image.licenses": "MIT",', None),
    ('      "org.opencontainers.image.revision": "0455d0d28c4526937380505153e65a843d8612e8",', None),
    ('      "org.opencontainers.image.source":', '"https://github.com/MetaCubeX/mihomo",'),
    ('      "org.opencontainers.image.title": "mihomo",', None),
    ('      "org.opencontainers.image.url": "https://github.com/MetaCubeX/mihomo",', None),
    ('      "org.opencontainers.image.version": "v1.19.34"', None),
    ('    }', None),
    ('  }', None),
    ('}', None),
]
LH = 28
hl = (5, 6)
for i, (key, val) in enumerate(code_lines):
    y = code_top + i * LH
    if i in hl:
        d.rectangle([rx - 8, y - 2, rx + rw + 8, y + LH - 4], fill=HILITE)
        d.rectangle([rx - 8, y - 2, rx - 4, y + LH - 4], fill=ACC)
    if val is not None:
        d.text((rx, y), key, font=f_code, fill=BLUE)
        d.text((rx + d.textlength(key, font=f_code), y), " " + val, font=f_code, fill="#e0a86a")
    else:
        d.text((rx, y), key, font=f_code, fill="#ffe08a" if i in hl else TEXT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mihomo-label.png")
img.save(out, "PNG", optimize=True)
print("saved", out, img.size)
