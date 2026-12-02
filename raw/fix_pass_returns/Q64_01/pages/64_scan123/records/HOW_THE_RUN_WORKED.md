# How the run worked: Q64_01_64_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_01_64_123

Page: cote 64, scan 123. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:19 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=9
2026-12-02 13:01:02 UTC  CROP  P01 P01_c01.jpg scan_box=263,55,527,319 size=700x700
2026-12-02 13:01:02 UTC  CROP  P02 P02_c01.jpg scan_box=243,402,427,790 size=332x700
2026-12-02 13:01:02 UTC  CROP  P03 P03_c01.jpg scan_box=786,315,908,455 size=610x700
2026-12-02 13:01:04 UTC  CROP  P04 P04_c01.jpg scan_box=983,320,1077,453 size=495x700
2026-12-02 13:01:04 UTC  CROP  P05 P05_c01.jpg scan_box=1246,317,1370,455 size=629x700
2026-12-02 13:01:04 UTC  CROP  P06 P06_c01.jpg scan_box=621,681,924,1032 size=604x700
2026-12-02 13:01:04 UTC  CROP  P06 P06_c02.jpg scan_box=999,624,1393,832 size=700x370
2026-12-02 13:01:05 UTC  CROP  P07 P07_c01.jpg scan_box=1485,691,1733,826 size=700x381
2026-12-02 13:01:05 UTC  CROP  P08 P08_c01.jpg scan_box=1063,987,1150,1062 size=700x603
2026-12-02 13:01:05 UTC  CROP  P09 P09_c01.jpg scan_box=658,1115,1043,1459 size=700x625
2026-12-02 13:01:06 UTC  CROP  P09 P09_c02.jpg scan_box=1282,985,1528,1351 size=470x700
2026-12-02 13:01:06 UTC  CROP  P09 P09_c03.jpg scan_box=1548,990,2130,1186 size=700x236
2026-12-02 13:01:07 UTC  CROP  P09 P09_c04.jpg scan_box=1548,1183,2181,1349 size=700x184
2026-12-02 13:01:07 UTC  CROP  P10 P10_c01.jpg scan_box=1309,1370,1414,1466 size=700x640
2026-12-02 13:01:07 UTC  CROP  P11 P11_c01.jpg scan_box=1451,1347,1755,1466 size=700x274
2026-12-02 13:01:07 UTC  CROP  P12 P12_c01.jpg scan_box=1005,1452,1408,1576 size=700x215
2026-12-02 13:01:08 UTC  CROP  P12 P12_c02.jpg scan_box=1436,1452,1605,1559 size=700x443
2026-12-02 13:03:29 UTC  READINGS  places=12 letters=24 seen_sha256=eee61968d9252685353d5aef518de7e5e970eb8d9a1cffe32e8dd64300cf5d9f
2026-12-02 13:05:29 UTC  CROP  P06 P06_c03.jpg scan_box=1881,773,2177,899 size=700x298 on=G02
2026-12-02 13:07:48 UTC  APPLY  places=12 changed=5 page_sha256=8d81141989228c6b58fc7c5b129c1e8da43f4ed65ba8831ce43fc4d7da2f7dea answers_sha256=6dd895d8eec65319e9244d32084b8e1e1640bed373b84180a088dc7908cf7f86 unknown_commands=0
2026-12-02 13:07:48 UTC  DONE  all conditions hold
2026-12-02 13:23:30 UTC  DONE  all conditions hold
```
