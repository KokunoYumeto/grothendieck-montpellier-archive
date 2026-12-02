# How the run worked: Q102_02_102_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_02_102_012

Page: cote 102, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:57 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=40
2026-12-02 09:24:33 UTC  CROP  P01 P01_c01.jpg scan_box=1399,44,1598,166 size=700x429
2026-12-02 09:24:33 UTC  CROP  P02 P02_c01.jpg scan_box=849,176,1038,258 size=700x304
2026-12-02 09:24:33 UTC  CROP  P03 P03_c01.jpg scan_box=1010,261,1115,334 size=700x487
2026-12-02 09:24:33 UTC  CROP  P04 P04_c01.jpg scan_box=1418,268,1553,333 size=700x337
2026-12-02 09:24:34 UTC  CROP  P05 P05_c01.jpg scan_box=668,331,765,413 size=700x592
2026-12-02 09:24:34 UTC  CROP  P06 P06_c01.jpg scan_box=490,909,1166,1043 size=700x139
2026-12-02 09:24:34 UTC  CROP  P08 P08_c01.jpg scan_box=1360,1041,1519,1106 size=700x286
2026-12-02 09:24:34 UTC  CROP  P10 P10_c01.jpg scan_box=765,1218,829,1284 size=679x700
2026-12-02 09:24:34 UTC  CROP  P12 P12_c01.jpg scan_box=1437,1195,1648,1268 size=700x242
2026-12-02 09:24:34 UTC  CROP  P13 P13_c01.jpg scan_box=308,1322,542,1398 size=700x227
2026-12-02 09:24:34 UTC  CROP  P14 P14_c01.jpg scan_box=908,1292,1257,1385 size=700x187
2026-12-02 09:24:35 UTC  CROP  P18 P18_c01.jpg scan_box=561,1470,672,1543 size=700x460
2026-12-02 09:24:35 UTC  CROP  P19 P19_c01.jpg scan_box=672,1432,1064,1531 size=700x177
2026-12-02 09:24:35 UTC  CROP  P21 P21_c01.jpg scan_box=327,1553,501,1622 size=700x278
2026-12-02 09:24:35 UTC  CROP  P22 P22_c01.jpg scan_box=1152,1504,1310,1575 size=700x315
2026-12-02 09:24:35 UTC  CROP  P24 P24_c01.jpg scan_box=577,1558,1281,1649 size=700x90
2026-12-02 09:24:35 UTC  CROP  P25 P25_c01.jpg scan_box=702,1678,937,1746 size=700x203
2026-12-02 09:24:36 UTC  CROP  P30 P30_c01.jpg scan_box=582,1872,977,1968 size=700x170
2026-12-02 09:24:36 UTC  CROP  P31 P31_c01.jpg scan_box=1010,1865,1116,1927 size=700x409
2026-12-02 09:24:36 UTC  CROP  P32 P32_c01.jpg scan_box=1326,1845,1581,1916 size=700x195
2026-12-02 09:24:36 UTC  CROP  P33 P33_c01.jpg scan_box=765,1953,947,2018 size=700x250
2026-12-02 09:24:36 UTC  CROP  P36 P36_c01.jpg scan_box=1218,1937,1419,1990 size=700x185
2026-12-02 09:24:36 UTC  CROP  P37 P37_c01.jpg scan_box=363,2034,437,2093 size=700x558
2026-12-02 09:24:36 UTC  CROP  P39 P39_c01.jpg scan_box=1420,1978,1535,2054 size=700x463
2026-12-02 09:25:51 UTC  CROP  P30 P30_c02.jpg scan_box=798,1874,953,1944 size=700x316
2026-12-02 09:25:52 UTC  CROP  P40 P40_c01.jpg scan_box=1518,1977,1633,2083 size=700x645
2026-12-02 09:26:37 UTC  READINGS  places=26 letters=50 seen_sha256=8250a06326ded178585b616b0f02795e47b78f38970558380be0403a6e893893
2026-12-02 09:28:29 UTC  CROP  P31 P31_c02.jpg scan_box=1117,1941,1264,1997 size=700x267
2026-12-02 09:28:29 UTC  CROP  X01 X01_c01.jpg scan_box=1134,1783,1208,1859 size=682x700 on=G05
2026-12-02 09:30:20 UTC  APPLY  places=26 changed=12 page_sha256=ab9c34f0014c86a9990dc6e2326e97a267714a0f85e7c3ea4343e19cf82b9e73 answers_sha256=887acd7a12666aefc40824ed34450b69af71bf2f401b9843a4d14bb54eff2657 unknown_commands=0
2026-12-02 09:30:20 UTC  DONE  all conditions hold
2026-12-02 09:50:13 UTC  DONE  all conditions hold
2026-12-02 09:53:01 UTC  DONE  all conditions hold
```
