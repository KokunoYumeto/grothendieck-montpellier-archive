# How the run worked: Q156x6_12_156-6_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_12_156-6_092

Page: cote 156-6, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:29:10 UTC  PLACES  places=16 pictures=4 his=8 placed_by_map=23
2026-12-03 09:30:04 UTC  CROP  P01 P01_c01.jpg scan_box=1209,109,1572,238 size=700x249
2026-12-03 09:30:04 UTC  CROP  P03 P03_c01.jpg scan_box=1055,199,1542,283 size=700x121
2026-12-03 09:30:04 UTC  CROP  P04 P04_c01.jpg scan_box=1110,284,1502,370 size=700x154
2026-12-03 09:30:04 UTC  CROP  P05 P05_c01.jpg scan_box=1419,379,1612,453 size=700x268
2026-12-03 09:30:04 UTC  CROP  P06 P06_c01.jpg scan_box=274,714,628,849 size=700x267
2026-12-03 09:30:04 UTC  CROP  P07 P07_c01.jpg scan_box=290,845,686,974 size=700x228
2026-12-03 09:30:04 UTC  CROP  P09 P09_c01.jpg scan_box=505,945,713,1032 size=700x293
2026-12-03 09:30:05 UTC  CROP  P10 P10_c01.jpg scan_box=1207,903,1549,991 size=700x180
2026-12-03 09:30:05 UTC  CROP  P11 P11_c01.jpg scan_box=540,1076,652,1146 size=700x438
2026-12-03 09:30:05 UTC  CROP  P13 P13_c01.jpg scan_box=763,1516,984,1567 size=700x162
2026-12-03 09:30:05 UTC  CROP  P15 P15_c01.jpg scan_box=1132,1780,1300,1862 size=700x342
2026-12-03 09:30:05 UTC  CROP  P16 P16_c01.jpg scan_box=1393,1849,1598,1924 size=700x256
2026-12-03 09:30:05 UTC  CROP  P17 P17_c01.jpg scan_box=854,1969,1118,2061 size=700x244
2026-12-03 09:30:05 UTC  CROP  P20 P20_c01.jpg scan_box=291,2213,390,2312 size=700x700
2026-12-03 09:30:06 UTC  CROP  P21 P21_c01.jpg scan_box=470,2211,577,2310 size=700x648
2026-12-03 09:30:06 UTC  CROP  P22 P22_c01.jpg scan_box=1163,2155,1284,2260 size=700x607
2026-12-03 09:30:06 UTC  CROP  P22 P22_c02.jpg scan_box=649,2205,720,2288 size=599x700
2026-12-03 09:31:35 UTC  READINGS  places=16 letters=31 seen_sha256=c5b3ac7c1009e7cf8e42f4ee250378c0bad9bb39a5e3c42e44f8a4e66940e6c1
2026-12-03 09:33:25 UTC  APPLY  places=16 changed=8 page_sha256=f5032201dddbed836b255975deeefde5550ae5f5e55645bc8c343e02b08eb7c1 answers_sha256=799491670082987cf1066d289b3d494a560b115379aa62d99955756c4cde68f7 unknown_commands=0
2026-12-03 09:33:25 UTC  DONE  all conditions hold
```
