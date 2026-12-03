# How the run worked: Q157x4_57_157-4_288

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_57_157-4_288

Page: cote 157-4, scan 288. Written by tools/done.py from out/progress.log, 2026-12-03 16:32:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:05:42 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=22
2026-12-03 16:08:27 UTC  CROP  P01 P01_c01.jpg scan_box=505,99,645,176 size=700x385
2026-12-03 16:08:27 UTC  CROP  P04 P04_c01.jpg scan_box=601,270,955,351 size=700x160
2026-12-03 16:08:27 UTC  CROP  P05 P05_c01.jpg scan_box=617,443,882,528 size=700x225
2026-12-03 16:08:27 UTC  CROP  P06 P06_c01.jpg scan_box=558,598,808,710 size=700x314
2026-12-03 16:08:27 UTC  CROP  P08 P08_c01.jpg scan_box=1404,664,1520,735 size=700x428
2026-12-03 16:08:28 UTC  CROP  P11 P11_c01.jpg scan_box=570,857,693,966 size=700x620
2026-12-03 16:08:28 UTC  CROP  P13 P13_c01.jpg scan_box=1206,1059,1500,1156 size=700x231
2026-12-03 16:08:28 UTC  CROP  P15 P15_c01.jpg scan_box=852,1549,1084,1630 size=700x244
2026-12-03 16:08:28 UTC  CROP  P15 P15_c02.jpg scan_box=1164,1379,1663,1531 size=700x213 on=page.jpg
2026-12-03 16:08:29 UTC  CROP  P17 P17_c01.jpg scan_box=1465,1599,1584,1674 size=700x441
2026-12-03 16:08:29 UTC  CROP  P19 P19_c01.jpg scan_box=241,2171,392,2279 size=700x501
2026-12-03 16:08:29 UTC  CROP  P21 P21_c01.jpg scan_box=1347,2152,1606,2232 size=700x216
2026-12-03 16:08:29 UTC  CROP  P22 P22_c01.jpg scan_box=1373,2223,1513,2304 size=700x405
2026-12-03 16:08:29 UTC  CROP  P23 P23_c01.jpg scan_box=21,1128,107,1545 size=144x700
2026-12-03 16:08:30 UTC  CROP  P23 P23_c02.jpg scan_box=95,805,235,1148 size=286x700 on=page.jpg
2026-12-03 16:10:03 UTC  READINGS  places=13 letters=13 seen_sha256=35cdc7857384649dcbc8e3e01d343b91971a43a58ada1d0d7a8452f60c915ece
2026-12-03 16:13:09 UTC  CROP  P16 P16_c01.jpg scan_box=894,1602,1092,1682 size=700x283 on=G04
2026-12-03 16:15:56 UTC  APPLY  places=13 changed=10 page_sha256=6bda4b0e2ec6c7af7a39da2feda4a321a1f7a56118dbd8d9f13211dd2685d8b4 answers_sha256=c33f33a69d914295336b519f01426359391a930d9626546ece82deb423d41f28 unknown_commands=0
2026-12-03 16:15:56 UTC  DONE  all conditions hold
2026-12-03 16:32:04 UTC  DONE  all conditions hold
```
