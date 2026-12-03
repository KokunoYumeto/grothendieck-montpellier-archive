# How the run worked: Q157x4_59_157-4_295

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_59_157-4_295

Page: cote 157-4, scan 295. Written by tools/done.py from out/progress.log, 2026-12-03 19:03:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:59:43 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 19:00:28 UTC  CROP  P01 P01_c01.jpg scan_box=1119,18,1657,141 size=700x160 on=G01
2026-12-03 19:00:28 UTC  CROP  P02 P02_c01.jpg scan_box=467,312,624,428 size=700x517 on=G02
2026-12-03 19:00:28 UTC  CROP  P03 P03_c01.jpg scan_box=707,322,855,385 size=700x298 on=G02
2026-12-03 19:00:28 UTC  CROP  P05 P05_c01.jpg scan_box=669,531,958,653 size=700x296 on=G02
2026-12-03 19:00:29 UTC  CROP  P06 P06_c01.jpg scan_box=940,823,1091,892 size=700x320 on=G02
2026-12-03 19:00:29 UTC  CROP  P09 P09_c01.jpg scan_box=993,940,1601,1050 size=700x127 on=G03
2026-12-03 19:00:29 UTC  CROP  P11 P11_c01.jpg scan_box=1120,1511,1315,1612 size=700x363 on=G04
2026-12-03 19:00:29 UTC  CROP  P13 P13_c01.jpg scan_box=320,1917,442,1992 size=700x430 on=G05
2026-12-03 19:00:29 UTC  CROP  P14 P14_c01.jpg scan_box=1179,2002,1416,2087 size=700x251 on=G05
2026-12-03 19:01:28 UTC  READINGS  places=9 letters=9 seen_sha256=896382d004893d2d21a2ffa42eaed7005f70fcf1790b2c50aae867cbb64c9aec
2026-12-03 19:02:38 UTC  CROP  P01 P01_c02.jpg scan_box=1164,35,1563,105 size=700x123 on=G01
2026-12-03 19:02:38 UTC  CROP  P16 P16_c01.jpg scan_box=602,2286,929,2351 size=700x139 on=G05
2026-12-03 19:03:37 UTC  APPLY  places=9 changed=8 page_sha256=141d0b3c0f5c00166faba619a2ef53334291e199d01c09b5bb8c8bf99f0e4320 answers_sha256=b9f0ed83624a0e99c76b879a0961c8df92e3e4d804eb5c9662de19c265b4cad7 unknown_commands=0
2026-12-03 19:03:37 UTC  DONE  all conditions hold
```
