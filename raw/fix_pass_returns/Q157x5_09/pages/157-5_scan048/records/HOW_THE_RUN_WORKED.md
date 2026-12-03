# How the run worked: Q157x5_09_157-5_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_09_157-5_048

Page: cote 157-5, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 16:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:34:57 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=35
2026-12-03 16:37:21 UTC  CROP  P02 P02_c01.jpg scan_box=1444,121,1541,195 size=700x534
2026-12-03 16:37:21 UTC  CROP  P05 P05_c01.jpg scan_box=1050,315,1306,405 size=700x246
2026-12-03 16:37:22 UTC  CROP  P07 P07_c01.jpg scan_box=1189,393,1652,509 size=700x175
2026-12-03 16:37:22 UTC  CROP  P09 P09_c01.jpg scan_box=457,765,602,831 size=700x319
2026-12-03 16:37:22 UTC  CROP  P19 P19_c01.jpg scan_box=310,1266,662,1377 size=700x221
2026-12-03 16:37:22 UTC  CROP  P20 P20_c01.jpg scan_box=1373,1195,1528,1274 size=700x357
2026-12-03 16:37:22 UTC  CROP  P22 P22_c01.jpg scan_box=1225,1245,1517,1374 size=700x309
2026-12-03 16:37:22 UTC  CROP  P23 P23_c01.jpg scan_box=490,1612,608,1710 size=700x581
2026-12-03 16:37:23 UTC  CROP  P25 P25_c01.jpg scan_box=1391,1446,1485,1525 size=700x588
2026-12-03 16:37:23 UTC  CROP  P26 P26_c01.jpg scan_box=290,1629,527,1723 size=700x278 on=G03
2026-12-03 16:37:23 UTC  CROP  P32 P32_c01.jpg scan_box=620,1975,718,2063 size=700x629
2026-12-03 16:39:56 UTC  READINGS  places=11 letters=11 seen_sha256=9a423ea1956ecb09a41235af8a01ef681932e658625d7b87cf0cb323a055c4ee
2026-12-03 16:42:42 UTC  CROP  P23 P23_c02.jpg scan_box=318,1603,564,1701 size=700x279 on=G03
2026-12-03 16:45:00 UTC  APPLY  places=11 changed=8 page_sha256=acd8a6eea785ce4f8651a6a8224b4f3dc29d6a8affc22c221657e1ccf12636cd answers_sha256=d9fc20bafb3352c724581172f1ffa7deda49f6c6156d250d98cff202a3ee9bec unknown_commands=0
2026-12-03 16:45:00 UTC  DONE  all conditions hold
2026-12-03 16:45:37 UTC  DONE  all conditions hold
```
