# How the run worked: Q67_16_67_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_16_67_088

Page: cote 67, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 08:32:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:26:08 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=27
2026-12-03 08:27:44 UTC  CROP  P01 P01_c01.jpg scan_box=732,369,1227,497 size=700x181
2026-12-03 08:27:44 UTC  CROP  P02 P02_c01.jpg scan_box=484,505,786,614 size=700x253
2026-12-03 08:27:44 UTC  CROP  P03 P03_c01.jpg scan_box=1529,473,1757,562 size=700x273
2026-12-03 08:27:44 UTC  CROP  P04 P04_c01.jpg scan_box=301,749,541,843 size=700x274
2026-12-03 08:27:44 UTC  CROP  P05 P05_c01.jpg scan_box=1366,717,1513,793 size=700x362
2026-12-03 08:27:45 UTC  CROP  P07 P07_c01.jpg scan_box=702,870,950,952 size=700x231
2026-12-03 08:27:45 UTC  CROP  P09 P09_c01.jpg scan_box=842,957,1050,1056 size=700x333
2026-12-03 08:27:45 UTC  CROP  P09 P09_c02.jpg scan_box=1225,935,1422,1056 size=700x430
2026-12-03 08:27:45 UTC  CROP  P10 P10_c01.jpg scan_box=486,1204,783,1334 size=700x306
2026-12-03 08:27:45 UTC  CROP  P10 P10_c02.jpg scan_box=1445,1154,1845,1376 size=700x388
2026-12-03 08:27:45 UTC  CROP  P11 P11_c01.jpg scan_box=864,1492,1171,1607 size=700x262
2026-12-03 08:27:46 UTC  CROP  P12 P12_c01.jpg scan_box=297,1707,632,1808 size=700x211
2026-12-03 08:27:46 UTC  CROP  P13 P13_c01.jpg scan_box=1223,1737,1520,1834 size=700x229
2026-12-03 08:27:46 UTC  CROP  P14 P14_c01.jpg scan_box=302,2004,581,2109 size=700x263
2026-12-03 08:27:46 UTC  CROP  P15 P15_c01.jpg scan_box=1323,1899,1633,2035 size=700x307
2026-12-03 08:27:46 UTC  CROP  P19 P19_c01.jpg scan_box=1180,2262,1384,2390 size=700x439
2026-12-03 08:27:46 UTC  CROP  P20 P20_c01.jpg scan_box=1029,2435,1364,2552 size=700x244
2026-12-03 08:27:47 UTC  CROP  P21 P21_c01.jpg scan_box=255,2573,656,2727 size=700x269
2026-12-03 08:27:47 UTC  CROP  P23 P23_c01.jpg scan_box=934,2652,1061,2754 size=700x562
2026-12-03 08:27:47 UTC  CROP  P24 P24_c01.jpg scan_box=1146,2633,1388,2731 size=700x283
2026-12-03 08:27:47 UTC  CROP  P26 P26_c01.jpg scan_box=560,2763,1221,2865 size=700x108
2026-12-03 08:27:47 UTC  CROP  P27 P27_c01.jpg scan_box=908,2809,1254,2918 size=700x221
2026-12-03 08:27:48 UTC  CROP  P27 P27_c02.jpg scan_box=1672,2765,2072,2875 size=700x192
2026-12-03 08:27:48 UTC  CROP  P29 P29_c01.jpg scan_box=223,1348,364,2288 size=105x700 on=page.jpg
2026-12-03 08:29:28 UTC  READINGS  places=23 letters=46 seen_sha256=f510f9f591bdc007ef127d5545a1730ce56327f9b985a9a5ddeea24fc37a7115
2026-12-03 08:31:09 UTC  CROP  X01 X01_c01.jpg scan_box=851,868,947,928 size=700x438 on=G02
2026-12-03 08:31:09 UTC  CROP  P29 P29_c02.jpg scan_box=1535,889,1906,1059 size=700x321 on=G02
2026-12-03 08:32:32 UTC  APPLY  places=23 changed=11 page_sha256=bfcddb1164737fe19e0756b495ebd92a5d850d9db1fb4f488dc8c68c9752f553 answers_sha256=49eac0d542f5ce99bff83af2c8c2708993189d28db1d92adec845b29c0beec9f unknown_commands=0
2026-12-03 08:32:32 UTC  DONE  all conditions hold
```
