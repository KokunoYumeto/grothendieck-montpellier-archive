# How the run worked: Q157x2_04_157-2_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_04_157-2_021

Page: cote 157-2, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 12 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:28 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=20
2026-12-03 15:51:25 UTC  CROP  P02 P02_c01.jpg scan_box=1084,176,1191,270 size=700x615
2026-12-03 15:51:25 UTC  CROP  P03 P03_c01.jpg scan_box=390,306,548,374 size=700x301
2026-12-03 15:51:25 UTC  CROP  P07 P07_c01.jpg scan_box=585,931,1147,1010 size=700x98
2026-12-03 15:51:26 UTC  CROP  P13 P13_c01.jpg scan_box=1434,1517,1553,1580 size=700x371
2026-12-03 15:51:26 UTC  CROP  P13 P13_c02.jpg scan_box=265,1701,491,1774 size=700x226
2026-12-03 15:51:26 UTC  CROP  P15 P15_c01.jpg scan_box=852,1797,987,1880 size=700x430
2026-12-03 15:51:27 UTC  CROP  P17 P17_c01.jpg scan_box=879,1864,1088,1958 size=700x315
2026-12-03 15:51:27 UTC  CROP  P20 P20_c01.jpg scan_box=694,2242,926,2331 size=700x269
2026-12-03 15:52:32 UTC  CROP  P07 P07_c02.jpg scan_box=592,943,888,1010 size=700x158
2026-12-03 15:52:32 UTC  CROP  P07 P07_c03.jpg scan_box=1031,933,1135,996 size=700x424
2026-12-03 15:52:56 UTC  READINGS  places=7 letters=7 seen_sha256=d0730c1c38e16790ee11b8c0b6cd69cf1e78fdbaa039d56c00f66e5c5a321919
2026-12-03 15:55:57 UTC  CROP  X01 X01_c01.jpg scan_box=633,271,750,359 size=700x526 on=G01
2026-12-03 15:55:57 UTC  CROP  X02 X02_c01.jpg scan_box=638,642,732,730 size=700x655 on=G02
2026-12-03 15:55:58 UTC  CROP  X03 X03_c01.jpg scan_box=827,646,914,731 size=700x684 on=G02
2026-12-03 15:55:58 UTC  CROP  X04 X04_c01.jpg scan_box=1184,1018,1292,1097 size=700x512 on=G03
2026-12-03 15:55:58 UTC  CROP  X05 X05_c01.jpg scan_box=1414,1018,1504,1098 size=700x622 on=G03
2026-12-03 15:55:58 UTC  CROP  X06 X06_c01.jpg scan_box=1549,1010,1642,1094 size=700x632 on=G03
2026-12-03 15:55:58 UTC  CROP  X07 X07_c01.jpg scan_box=1325,1161,1423,1238 size=700x550 on=G03
2026-12-03 15:55:59 UTC  CROP  X08 X08_c01.jpg scan_box=620,1635,900,1720 size=700x212 on=G04
2026-12-03 15:55:59 UTC  CROP  X09 X09_c01.jpg scan_box=1304,1756,1408,1843 size=700x586 on=G04
2026-12-03 15:55:59 UTC  CROP  X10 X10_c01.jpg scan_box=1032,641,1116,705 size=700x533 on=G02
2026-12-03 15:55:59 UTC  CROP  X11 X11_c01.jpg scan_box=803,730,874,792 size=700x611 on=G02
2026-12-03 15:56:00 UTC  CROP  X12 X12_c01.jpg scan_box=1511,892,1618,970 size=700x510 on=G03
2026-12-03 15:57:44 UTC  APPLY  places=7 changed=17 page_sha256=d174b57107dbf61eff1be4e016b8ada37f33ac4ebf363c31a1cc6b0faa56a40e answers_sha256=b2d44d97d51a1909c3417c87ef60d0158b56a8cda127165857819deea67836bd unknown_commands=0
2026-12-03 15:57:44 UTC  DONE  all conditions hold
2026-12-03 16:01:20 UTC  DONE  all conditions hold
```
