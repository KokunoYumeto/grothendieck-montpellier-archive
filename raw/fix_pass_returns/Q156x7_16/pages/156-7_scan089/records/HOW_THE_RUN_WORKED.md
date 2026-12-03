# How the run worked: Q156x7_16_156-7_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_16_156-7_089

Page: cote 156-7, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 15:36:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:21 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=13
2026-12-03 15:21:16 UTC  CROP  P01 P01_c01.jpg scan_box=393,238,749,334 size=700x189
2026-12-03 15:21:16 UTC  CROP  P03 P03_c01.jpg scan_box=538,397,908,483 size=700x163
2026-12-03 15:21:16 UTC  CROP  P04 P04_c01.jpg scan_box=396,504,794,595 size=700x160
2026-12-03 15:21:17 UTC  CROP  P05 P05_c01.jpg scan_box=728,580,1080,674 size=700x187
2026-12-03 15:21:17 UTC  CROP  P05 P05_c02.jpg scan_box=1207,550,1672,619 size=700x104
2026-12-03 15:21:17 UTC  CROP  P08 P08_c01.jpg scan_box=467,876,1404,987 size=700x83
2026-12-03 15:21:17 UTC  CROP  P09 P09_c01.jpg scan_box=752,941,1402,1067 size=700x136
2026-12-03 15:21:18 UTC  CROP  P10 P10_c01.jpg scan_box=717,1111,804,1195 size=700x676
2026-12-03 15:21:18 UTC  CROP  P11 P11_c01.jpg scan_box=1248,1133,1656,1243 size=700x189
2026-12-03 15:21:18 UTC  CROP  P11 P11_c02.jpg scan_box=846,1158,1114,1299 size=700x368
2026-12-03 15:21:18 UTC  CROP  P12 P12_c01.jpg scan_box=1254,1437,1514,1518 size=700x218
2026-12-03 15:21:19 UTC  CROP  P12 P12_c02.jpg scan_box=441,1744,775,1843 size=700x207
2026-12-03 15:21:19 UTC  CROP  P13 P13_c01.jpg scan_box=543,1994,1326,2087 size=700x83
2026-12-03 15:22:30 UTC  READINGS  places=10 letters=20 seen_sha256=e0cd90979edf4fdd80a7db9ad33101e56c9fb1e8a00be3ad80d90ccc7deb4086
2026-12-03 15:23:18 UTC  CROP  P04 P04_c02.jpg scan_box=287,598,652,705 size=700x205
2026-12-03 15:23:18 UTC  CROP  P12 P12_c03.jpg scan_box=249,1838,685,1963 size=700x201
2026-12-03 15:26:20 UTC  APPLY  places=10 changed=4 page_sha256=c87cfaad76697e9dfe0bb0469754cdbf9fea352ae33f9fca034cff26d79c9ddf answers_sha256=4901ca7fa5d71d90deb7ce411b0014c99b3db295ecfd234772388a0e1bc287ab unknown_commands=0
2026-12-03 15:26:20 UTC  DONE  all conditions hold
2026-12-03 15:36:52 UTC  DONE  all conditions hold
```
