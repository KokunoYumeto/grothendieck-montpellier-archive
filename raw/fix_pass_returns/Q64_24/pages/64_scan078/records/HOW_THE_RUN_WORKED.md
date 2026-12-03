# How the run worked: Q64_24_64_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_24_64_078

Page: cote 64, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:56 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=26
2026-12-03 15:24:53 UTC  CROP  P02 P02_c01.jpg scan_box=274,180,351,243 size=700x573
2026-12-03 15:24:54 UTC  CROP  P03 P03_c01.jpg scan_box=627,165,680,235 size=530x700
2026-12-03 15:24:54 UTC  CROP  P04 P04_c01.jpg scan_box=653,314,972,428 size=700x250
2026-12-03 15:24:54 UTC  CROP  P05 P05_c01.jpg scan_box=610,463,913,573 size=700x254
2026-12-03 15:24:55 UTC  CROP  P08 P08_c01.jpg scan_box=606,777,1070,875 size=700x148
2026-12-03 15:24:55 UTC  CROP  P09 P09_c01.jpg scan_box=626,875,1206,969 size=700x113
2026-12-03 15:24:55 UTC  CROP  P11 P11_c01.jpg scan_box=1213,882,1320,945 size=700x412
2026-12-03 15:24:56 UTC  CROP  P13 P13_c01.jpg scan_box=738,1144,1058,1254 size=700x241
2026-12-03 15:24:56 UTC  CROP  P14 P14_c01.jpg scan_box=296,1099,404,1158 size=700x382 on=G03
2026-12-03 15:24:57 UTC  CROP  P15 P15_c01.jpg scan_box=300,1204,399,1254 size=700x354 on=G03
2026-12-03 15:24:57 UTC  CROP  P16 P16_c01.jpg scan_box=522,1282,896,1377 size=700x178
2026-12-03 15:24:57 UTC  CROP  P16 P16_c02.jpg scan_box=1159,1283,1355,1354 size=700x254
2026-12-03 15:24:57 UTC  CROP  P19 P19_c01.jpg scan_box=442,1563,604,1614 size=700x220
2026-12-03 15:24:58 UTC  CROP  P20 P20_c01.jpg scan_box=948,1429,1546,1584 size=700x181
2026-12-03 15:24:58 UTC  CROP  P21 P21_c01.jpg scan_box=1206,1480,1516,1567 size=700x196
2026-12-03 15:24:58 UTC  CROP  P22 P22_c01.jpg scan_box=1153,1563,1550,1659 size=700x169
2026-12-03 15:24:59 UTC  CROP  P24 P24_c01.jpg scan_box=1005,1703,1118,1762 size=700x365
2026-12-03 15:24:59 UTC  CROP  P26 P26_c01.jpg scan_box=1069,1902,1350,1989 size=700x217
2026-12-03 15:24:59 UTC  CROP  P27 P27_c01.jpg scan_box=1411,1883,1478,1966 size=565x700
2026-12-03 15:26:33 UTC  READINGS  places=18 letters=36 seen_sha256=cd8f6a64f4b91f234da968f7e6efa8789a3d65283602216b38455fac7431e765
2026-12-03 15:28:01 UTC  CROP  P04 P04_c02.jpg scan_box=1043,318,1670,415 size=700x108
2026-12-03 15:29:27 UTC  APPLY  places=18 changed=11 page_sha256=a5f4999e52ea50f45c02f44031e4e6570f167cfab45e7402f09695954cc1254e answers_sha256=fff2cbc524eebc75b5915824d3fecf4b85660c21b20ae953614e346f806e875b unknown_commands=0
2026-12-03 15:29:27 UTC  DONE  all conditions hold
```
