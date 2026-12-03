# How the run worked: Q157x1_33_157-1_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_33_157-1_166

Page: cote 157-1, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:41 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-03 15:12:59 UTC  CROP  P01 P01_c01.jpg scan_box=665,78,808,121 size=700x210
2026-12-03 15:12:59 UTC  CROP  P03 P03_c01.jpg scan_box=255,383,355,451 size=700x476
2026-12-03 15:12:59 UTC  CROP  P05 P05_c01.jpg scan_box=680,614,789,674 size=700x385
2026-12-03 15:13:00 UTC  CROP  P06 P06_c01.jpg scan_box=1090,673,1304,777 size=700x340
2026-12-03 15:13:00 UTC  CROP  P07 P07_c01.jpg scan_box=407,764,795,903 size=700x251
2026-12-03 15:13:00 UTC  CROP  P10 P10_c01.jpg scan_box=684,1109,1035,1221 size=700x223
2026-12-03 15:13:00 UTC  CROP  P12 P12_c01.jpg scan_box=258,1588,1132,1776 size=700x151
2026-12-03 15:13:01 UTC  CROP  P13 P13_c01.jpg scan_box=629,1705,843,1786 size=700x265
2026-12-03 15:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=660,1708,1081,1836 size=700x213 on=G04
2026-12-03 15:13:01 UTC  CROP  P15 P15_c01.jpg scan_box=1044,1685,1428,1814 size=700x235 on=G04
2026-12-03 15:13:02 UTC  CROP  P16 P16_c01.jpg scan_box=651,1836,782,1937 size=700x540
2026-12-03 15:13:02 UTC  CROP  P17 P17_c01.jpg scan_box=769,1826,1074,1937 size=700x255
2026-12-03 15:13:02 UTC  CROP  P18 P18_c01.jpg scan_box=930,1960,1077,2048 size=700x419
2026-12-03 15:13:03 UTC  CROP  P19 P19_c01.jpg scan_box=961,2028,1311,2136 size=700x216
2026-12-03 15:13:03 UTC  CROP  P20 P20_c01.jpg scan_box=912,2103,1460,2225 size=700x156
2026-12-03 15:14:16 UTC  READINGS  places=15 letters=15 seen_sha256=2a16a794494161f5d1863ee66fedf610409a8217d8136fbaf3224b500f75d267
2026-12-03 15:15:47 UTC  CROP  P10 P10_c02.jpg scan_box=1004,1204,1136,1284 size=700x424
2026-12-03 15:15:47 UTC  CROP  P12 P12_c02.jpg scan_box=827,1536,1605,1642 size=700x95
2026-12-03 15:15:48 UTC  CROP  P20 P20_c02.jpg scan_box=295,2151,807,2264 size=700x154
2026-12-03 15:15:48 UTC  CROP  X01 X01_c01.jpg scan_box=1338,670,1559,739 size=700x219 on=G02
2026-12-03 15:15:48 UTC  CROP  X02 X02_c01.jpg scan_box=407,867,531,931 size=700x361 on=G02
2026-12-03 15:15:48 UTC  CROP  X03 X03_c01.jpg scan_box=1053,1714,1151,1785 size=700x507 on=G04
2026-12-03 15:18:26 UTC  APPLY  places=15 changed=16 page_sha256=5d5aebd675d38477bd774ed2bdb97e59c360bc9c77d20e0a59e4ca27a3bf9812 answers_sha256=ed1ab10139929d99b2779c6102bd1235d1cb32dfa79a06b17e023107c615e945 unknown_commands=0
2026-12-03 15:18:26 UTC  DONE  all conditions hold
```
