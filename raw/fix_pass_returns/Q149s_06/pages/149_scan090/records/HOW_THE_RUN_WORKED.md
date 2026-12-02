# How the run worked: Q149s_06_149_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_06_149_090

Page: cote 149, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:59 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=32
2026-12-02 15:51:43 UTC  CROP  P02 P02_c01.jpg scan_box=729,340,1073,428 size=700x179
2026-12-02 15:51:44 UTC  CROP  P03 P03_c01.jpg scan_box=1274,344,1360,422 size=700x635
2026-12-02 15:51:44 UTC  CROP  P06 P06_c01.jpg scan_box=1197,631,1523,728 size=700x208
2026-12-02 15:51:44 UTC  CROP  P10 P10_c01.jpg scan_box=1326,820,1397,947 size=391x700
2026-12-02 15:51:44 UTC  CROP  P11 P11_c01.jpg scan_box=1479,814,1556,910 size=561x700
2026-12-02 15:51:44 UTC  CROP  P12 P12_c01.jpg scan_box=336,982,411,1064 size=640x700
2026-12-02 15:51:44 UTC  CROP  P15 P15_c01.jpg scan_box=712,1165,1021,1271 size=700x240
2026-12-02 15:51:44 UTC  CROP  P19 P19_c01.jpg scan_box=733,1307,886,1377 size=700x320
2026-12-02 15:51:45 UTC  CROP  P20 P20_c01.jpg scan_box=906,1243,1361,1377 size=700x206
2026-12-02 15:51:45 UTC  CROP  P23 P23_c01.jpg scan_box=1218,1770,1399,1839 size=700x267
2026-12-02 15:51:45 UTC  CROP  P25 P25_c01.jpg scan_box=1003,1982,1225,2076 size=700x296
2026-12-02 15:51:45 UTC  CROP  X01 X01_c01.jpg scan_box=949,587,1332,688 size=700x185 on=G01
2026-12-02 15:51:45 UTC  CROP  X02 X02_c01.jpg scan_box=899,762,1031,864 size=700x541 on=G01
2026-12-02 15:51:45 UTC  CROP  X03 X03_c01.jpg scan_box=1146,763,1262,843 size=700x483 on=G01
2026-12-02 15:53:27 UTC  READINGS  places=13 letters=18 seen_sha256=e4d276668978f601d8ac83074327ef214303daa5b4f524f69ecaa8148f7585c7
2026-12-02 15:55:28 UTC  CROP  P04 P04_c01.jpg scan_box=1112,436,1351,532 size=700x281 on=G01
2026-12-02 15:55:28 UTC  CROP  X04 X04_c01.jpg scan_box=1454,1849,1655,1952 size=700x359 on=G04
2026-12-02 15:55:28 UTC  CROP  X05 X05_c01.jpg scan_box=1052,1928,1515,1998 size=700x106 on=G04
2026-12-02 15:55:28 UTC  CROP  X06 X06_c01.jpg scan_box=665,2140,1045,2243 size=700x190 on=G04
2026-12-02 15:55:29 UTC  CROP  X07 X07_c01.jpg scan_box=1008,2205,1140,2286 size=700x430 on=G04
2026-12-02 15:55:29 UTC  CROP  X08 X08_c01.jpg scan_box=1172,2152,1258,2241 size=676x700 on=G04
2026-12-02 15:55:29 UTC  CROP  X09 X09_c01.jpg scan_box=1394,2170,1516,2277 size=700x614 on=G04
2026-12-02 15:59:43 UTC  CROP  X10 X10_c01.jpg scan_box=1507,657,1649,741 size=700x414 on=G02
2026-12-02 16:01:49 UTC  APPLY  places=13 changed=16 page_sha256=d3827e2644c245cddacaea3eaa61ead4ae4be4b0baf61960ebebea83be32ed44 answers_sha256=cfca2ae30c75c5e28205ac950daabbc0435f6983a18182a6b392ade57ce40084 unknown_commands=0
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
