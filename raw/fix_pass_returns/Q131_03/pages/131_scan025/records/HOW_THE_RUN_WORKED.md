# How the run worked: Q131_03_131_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_03_131_025

Page: cote 131, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: P12 (none (G02 x1.00)), X01 (none (G03 x0.98)).

## The log

```
2026-12-02 11:41:53 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=29
2026-12-02 11:44:10 UTC  CROP  P01 P01_c01.jpg scan_box=235,48,499,123 size=700x199
2026-12-02 11:44:10 UTC  CROP  P04 P04_c01.jpg scan_box=503,231,792,324 size=700x225
2026-12-02 11:44:11 UTC  CROP  P05 P05_c01.jpg scan_box=964,227,1136,318 size=700x370
2026-12-02 11:44:11 UTC  CROP  P06 P06_c01.jpg scan_box=1556,314,1633,401 size=620x700
2026-12-02 11:44:11 UTC  CROP  P08 P08_c01.jpg scan_box=757,499,853,562 size=700x459
2026-12-02 11:44:11 UTC  CROP  P11 P11_c01.jpg scan_box=939,538,1511,674 size=700x166
2026-12-02 11:44:11 UTC  CROP  P13 P13_c01.jpg scan_box=704,676,1295,783 size=700x127
2026-12-02 11:44:11 UTC  CROP  P16 P16_c01.jpg scan_box=345,1136,887,1232 size=700x124
2026-12-02 11:44:12 UTC  CROP  P16 P16_c02.jpg scan_box=1183,1157,1563,1235 size=700x144
2026-12-02 11:44:12 UTC  CROP  P17 P17_c01.jpg scan_box=425,1307,524,1412 size=660x700
2026-12-02 11:44:12 UTC  CROP  P18 P18_c01.jpg scan_box=543,1323,1041,1397 size=700x104
2026-12-02 11:44:12 UTC  CROP  P18 P18_c02.jpg scan_box=1040,1322,1561,1388 size=700x89
2026-12-02 11:44:12 UTC  CROP  P18 P18_c03.jpg scan_box=674,1392,1434,1468 size=700x70
2026-12-02 11:44:12 UTC  CROP  P19 P19_c01.jpg scan_box=457,1467,587,1589 size=700x657 on=G04
2026-12-02 11:44:13 UTC  CROP  P20 P20_c01.jpg scan_box=600,1479,948,1552 size=700x147
2026-12-02 11:44:13 UTC  CROP  P21 P21_c01.jpg scan_box=1071,1538,1644,1650 size=700x137
2026-12-02 11:44:13 UTC  CROP  P22 P22_c01.jpg scan_box=665,1660,874,1741 size=700x271
2026-12-02 11:44:13 UTC  CROP  P22 P22_c02.jpg scan_box=881,1665,1242,1746 size=700x157
2026-12-02 11:44:13 UTC  CROP  P24 P24_c01.jpg scan_box=673,2012,755,2085 size=700x623
2026-12-02 11:44:14 UTC  CROP  P25 P25_c01.jpg scan_box=755,2012,831,2078 size=700x608
2026-12-02 11:44:14 UTC  CROP  P26 P26_c01.jpg scan_box=831,1995,920,2079 size=700x661
2026-12-02 11:44:14 UTC  CROP  P27 P27_c01.jpg scan_box=928,1993,1026,2080 size=700x621
2026-12-02 11:44:14 UTC  CROP  P29 P29_c01.jpg scan_box=1277,2005,1527,2078 size=700x204
2026-12-02 11:44:14 UTC  CROP  P30 P30_c01.jpg scan_box=31,1405,397,1593 size=700x360
2026-12-02 11:44:15 UTC  CROP  P31 P31_c01.jpg scan_box=45,885,343,981 size=700x226 on=page.jpg
2026-12-02 11:44:15 UTC  CROP  P32 P32_c01.jpg scan_box=1066,870,1336,981 size=700x288 on=page.jpg
2026-12-02 11:46:02 UTC  READINGS  places=24 letters=48 seen_sha256=6c5a7e2415bee0f9f71d2f0aa1dabfa2aae10a76d20364a3f12d5c71445372ed
2026-12-02 11:46:33 UTC  CROP  P30 P30_c02.jpg scan_box=82,228,458,333 size=700x195 on=G01
2026-12-02 11:46:33 UTC  CROP  P32 P32_c02.jpg scan_box=34,1405,397,1594 size=700x364 on=M01
2026-12-02 11:50:35 UTC  APPLY  places=24 changed=12 page_sha256=3b77ccae84251952f572bbc5c6e72768a04036dfb702761e87991ef61f654489 answers_sha256=afc8b697eb47fbf0eb6de2d944c9534d643ba57fe814003f5d779cc4f485a1db unknown_commands=0
2026-12-02 11:50:35 UTC  DONE  all conditions hold
2026-12-02 12:03:14 UTC  APPLY  places=24 changed=12 page_sha256=3b77ccae84251952f572bbc5c6e72768a04036dfb702761e87991ef61f654489 answers_sha256=e944cc55d09a93b2e9a97331d9f71580fff9d6fe96a97cf81bb14a62de4e7722 unknown_commands=0
2026-12-02 12:03:14 UTC  DONE  all conditions hold
2026-12-02 12:05:10 UTC  DONE  all conditions hold
```
