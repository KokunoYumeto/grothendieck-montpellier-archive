# How the run worked: Q157x5_98_157-5_524

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_98_157-5_524

Page: cote 157-5, scan 524. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:03 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=20
2026-12-03 15:52:03 UTC  CROP  P01 P01_c01.jpg scan_box=1084,101,1321,167 size=700x195
2026-12-03 15:52:03 UTC  CROP  P02 P02_c01.jpg scan_box=1198,252,1415,344 size=700x297
2026-12-03 15:52:03 UTC  CROP  P06 P06_c01.jpg scan_box=487,928,572,1058 size=458x700
2026-12-03 15:52:03 UTC  CROP  P08 P08_c01.jpg scan_box=1182,1144,1451,1260 size=700x302
2026-12-03 15:52:04 UTC  CROP  P10 P10_c01.jpg scan_box=972,1239,1093,1306 size=700x388
2026-12-03 15:52:04 UTC  CROP  P11 P11_c01.jpg scan_box=1339,1241,1504,1312 size=700x301
2026-12-03 15:52:04 UTC  CROP  P14 P14_c01.jpg scan_box=721,1659,864,1730 size=700x348
2026-12-03 15:52:04 UTC  CROP  P15 P15_c01.jpg scan_box=599,1742,1033,1847 size=700x169
2026-12-03 15:52:05 UTC  CROP  P16 P16_c01.jpg scan_box=1072,1704,1270,1794 size=700x318
2026-12-03 15:52:05 UTC  CROP  P17 P17_c01.jpg scan_box=1091,1901,1282,1983 size=700x301
2026-12-03 15:53:14 UTC  READINGS  places=10 letters=10 seen_sha256=9580dc6c97db1097387290110395c44764f47ae408dd5c7d36c04bce8516d4e6
2026-12-03 15:54:08 UTC  CROP  X01 X01_c01.jpg scan_box=1211,418,1493,484 size=700x164 on=G02
2026-12-03 15:54:08 UTC  CROP  X02 X02_c01.jpg scan_box=1237,486,1588,584 size=700x195 on=G02
2026-12-03 15:54:08 UTC  CROP  X03 X03_c01.jpg scan_box=1021,582,1400,692 size=700x203 on=G02
2026-12-03 15:54:09 UTC  CROP  X04 X04_c01.jpg scan_box=602,1442,1149,1568 size=700x161 on=G04
2026-12-03 15:54:09 UTC  CROP  X05 X05_c01.jpg scan_box=1210,1593,1659,1683 size=700x140 on=G04
2026-12-03 15:54:09 UTC  CROP  X06 X06_c01.jpg scan_box=931,1811,1322,1899 size=700x158 on=G05
2026-12-03 15:54:09 UTC  CROP  X07 X07_c01.jpg scan_box=1183,2085,1450,2165 size=700x210 on=G05
2026-12-03 15:54:10 UTC  CROP  X08 X08_c01.jpg scan_box=39,513,364,839 size=698x700 on=M01
2026-12-03 15:56:49 UTC  CROP  P22 P22_c01.jpg scan_box=0,482,475,917 size=700x641 on=page.jpg
2026-12-03 16:02:06 UTC  APPLY  places=10 changed=16 page_sha256=34e5d4ca3f23138c8054198f5b2bbc3185e36b0bf828616fa98c086104e9f94b answers_sha256=eeb07e11d611acf9762f7518ad831af93941f358044399bcc9bbd3fd480110fa unknown_commands=0
2026-12-03 16:02:06 UTC  DONE  all conditions hold
2026-12-03 16:07:10 UTC  DONE  all conditions hold
```
