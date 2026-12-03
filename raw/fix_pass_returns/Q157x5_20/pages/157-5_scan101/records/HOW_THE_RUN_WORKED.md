# How the run worked: Q157x5_20_157-5_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_20_157-5_101

Page: cote 157-5, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:48 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 18:14:46 UTC  CROP  P01 P01_c01.jpg scan_box=744,22,840,92 size=700x510
2026-12-03 18:14:47 UTC  CROP  P02 P02_c01.jpg scan_box=1162,137,1303,222 size=700x422
2026-12-03 18:14:47 UTC  CROP  P03 P03_c01.jpg scan_box=682,300,897,385 size=700x277
2026-12-03 18:14:47 UTC  CROP  P04 P04_c01.jpg scan_box=701,553,823,621 size=700x390
2026-12-03 18:14:47 UTC  CROP  P05 P05_c01.jpg scan_box=1163,566,1592,684 size=700x193
2026-12-03 18:14:47 UTC  CROP  P07 P07_c01.jpg scan_box=244,1243,335,1326 size=700x638 on=G03
2026-12-03 18:14:47 UTC  CROP  P08 P08_c01.jpg scan_box=1003,1193,1155,1287 size=700x433
2026-12-03 18:14:48 UTC  CROP  P08 P08_c02.jpg scan_box=1310,1174,1465,1262 size=700x397
2026-12-03 18:14:48 UTC  CROP  P11 P11_c01.jpg scan_box=852,1857,1019,1946 size=700x373
2026-12-03 18:14:48 UTC  CROP  P12 P12_c01.jpg scan_box=735,1923,906,2005 size=700x336
2026-12-03 18:14:48 UTC  CROP  P12 P12_c02.jpg scan_box=996,1900,1108,1985 size=700x531
2026-12-03 18:14:48 UTC  CROP  P13 P13_c01.jpg scan_box=1172,1900,1283,1963 size=700x397
2026-12-03 18:14:48 UTC  CROP  P15 P15_c01.jpg scan_box=1561,2218,1622,2307 size=480x700
2026-12-03 18:16:11 UTC  READINGS  places=11 letters=11 seen_sha256=c91a617fe0b67e5388853fd56fad29dc3b50aad0a929818d00a83a0bf23f31d7
2026-12-03 18:17:44 UTC  CROP  P06 P06_c01.jpg scan_box=352,830,565,946 size=700x381
2026-12-03 18:18:39 UTC  APPLY  places=11 changed=9 page_sha256=fa233fa471d600993329b4ebbf2eb43d84a60e6de8097c7e4ca43d3191e37950 answers_sha256=3977505929757def0ca07bcd1b3d370aa5e1eb194b89513c369372f4183e7ea9 unknown_commands=0
2026-12-03 18:18:39 UTC  DONE  all conditions hold
```
