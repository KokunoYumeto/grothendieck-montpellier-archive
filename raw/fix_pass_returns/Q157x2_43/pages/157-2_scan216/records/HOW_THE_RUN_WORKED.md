# How the run worked: Q157x2_43_157-2_216

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_43_157-2_216

Page: cote 157-2, scan 216. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:14 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=22
2026-12-03 15:54:01 UTC  CROP  P01 P01_c01.jpg scan_box=215,180,356,263 size=700x412
2026-12-03 15:54:01 UTC  CROP  P02 P02_c01.jpg scan_box=304,351,711,474 size=700x212
2026-12-03 15:54:01 UTC  CROP  P05 P05_c01.jpg scan_box=899,546,954,610 size=602x700
2026-12-03 15:54:01 UTC  CROP  P07 P07_c01.jpg scan_box=1017,595,1234,682 size=700x281
2026-12-03 15:54:01 UTC  CROP  P08 P08_c01.jpg scan_box=1362,557,1488,640 size=700x461
2026-12-03 15:54:02 UTC  CROP  P12 P12_c01.jpg scan_box=516,843,1082,999 size=700x193
2026-12-03 15:54:02 UTC  CROP  P12 P12_c02.jpg scan_box=1063,794,1584,952 size=700x212
2026-12-03 15:54:02 UTC  CROP  P15 P15_c01.jpg scan_box=1203,1179,1485,1284 size=700x261
2026-12-03 15:54:02 UTC  CROP  P16 P16_c01.jpg scan_box=607,1385,977,1552 size=700x316
2026-12-03 15:54:03 UTC  CROP  P16 P16_c02.jpg scan_box=746,1453,1080,1647 size=700x407
2026-12-03 15:55:18 UTC  READINGS  places=8 letters=8 seen_sha256=1240e9d0390288eb632cbb65d7ffdbc21dd319ebcd175f807f2755b84763177d
2026-12-03 15:55:29 UTC  CROP  X01 X01_c01.jpg scan_box=794,2177,949,2252 size=700x339 on=G03
2026-12-03 15:55:29 UTC  CROP  X02 X02_c01.jpg scan_box=445,2261,685,2329 size=700x198 on=G03
2026-12-03 15:57:07 UTC  APPLY  places=8 changed=7 page_sha256=75717256f30e19eb24d63a6ecc05fe9948cd2b7e7c901b0ef7b08617062d7704 answers_sha256=ce22d1629a3d3b5d750a807b0d0985986b9063960619acd55a1e9dbe28ae45dd unknown_commands=0
2026-12-03 15:57:07 UTC  DONE  all conditions hold
```
