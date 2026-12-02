# How the run worked: Q161x3_06_161-3_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_06_161-3_039

Page: cote 161-3, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: P01 (none (G01 x0.97)).

## The log

```
2026-12-02 08:42:49 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=35
2026-12-02 08:44:06 UTC  CROP  P02 P02_c01.jpg scan_box=295,115,642,185 size=700x141
2026-12-02 08:44:06 UTC  CROP  P04 P04_c01.jpg scan_box=221,270,432,354 size=700x279
2026-12-02 08:44:06 UTC  CROP  P05 P05_c01.jpg scan_box=773,344,878,417 size=700x487
2026-12-02 08:44:06 UTC  CROP  P06 P06_c01.jpg scan_box=1057,341,1188,413 size=700x385
2026-12-02 08:44:07 UTC  CROP  P09 P09_c01.jpg scan_box=617,490,794,557 size=700x265
2026-12-02 08:44:07 UTC  CROP  P09 P09_c02.jpg scan_box=826,472,1124,563 size=700x214
2026-12-02 08:44:07 UTC  CROP  P12 P12_c01.jpg scan_box=838,576,1306,664 size=700x132
2026-12-02 08:44:07 UTC  CROP  P12 P12_c02.jpg scan_box=1325,574,1495,652 size=700x321
2026-12-02 08:44:07 UTC  CROP  P13 P13_c01.jpg scan_box=294,837,500,928 size=700x309
2026-12-02 08:44:07 UTC  CROP  P15 P15_c01.jpg scan_box=409,785,794,850 size=700x118
2026-12-02 08:44:08 UTC  CROP  P15 P15_c02.jpg scan_box=762,750,1031,844 size=700x245
2026-12-02 08:44:08 UTC  CROP  P16 P16_c01.jpg scan_box=663,1052,994,1118 size=700x140
2026-12-02 08:44:08 UTC  CROP  P18 P18_c01.jpg scan_box=923,1179,1423,1264 size=700x119
2026-12-02 08:44:08 UTC  CROP  P18 P18_c02.jpg scan_box=302,1247,1305,1344 size=700x68
2026-12-02 08:44:08 UTC  CROP  P20 P20_c01.jpg scan_box=239,1494,547,1588 size=700x214
2026-12-02 08:44:08 UTC  CROP  P21 P21_c01.jpg scan_box=920,1487,1116,1558 size=700x254
2026-12-02 08:44:08 UTC  CROP  P22 P22_c01.jpg scan_box=806,1541,1115,1613 size=700x163
2026-12-02 08:44:09 UTC  CROP  P23 P23_c01.jpg scan_box=279,1629,361,1709 size=700x683
2026-12-02 08:44:09 UTC  CROP  P24 P24_c01.jpg scan_box=995,1599,1193,1657 size=700x205
2026-12-02 08:44:09 UTC  CROP  P25 P25_c01.jpg scan_box=1445,1630,1652,1716 size=700x291
2026-12-02 08:44:09 UTC  CROP  P26 P26_c01.jpg scan_box=716,1682,1174,1763 size=700x124
2026-12-02 08:44:09 UTC  CROP  P27 P27_c01.jpg scan_box=1030,1733,1186,1808 size=700x337
2026-12-02 08:44:10 UTC  CROP  P29 P29_c01.jpg scan_box=730,1782,1241,1864 size=700x112
2026-12-02 08:44:10 UTC  CROP  P31 P31_c01.jpg scan_box=489,1893,638,1964 size=700x334
2026-12-02 08:44:10 UTC  CROP  P32 P32_c01.jpg scan_box=1011,1870,1181,1933 size=700x259
2026-12-02 08:44:10 UTC  CROP  P34 P34_c01.jpg scan_box=329,1985,759,2104 size=700x194
2026-12-02 08:44:10 UTC  CROP  P34 P34_c02.jpg scan_box=740,2005,971,2126 size=700x367
2026-12-02 08:44:10 UTC  CROP  P36 P36_c01.jpg scan_box=11,592,445,1064 size=644x700 on=page.jpg
2026-12-02 08:44:11 UTC  CROP  P37 P37_c01.jpg scan_box=7,897,445,1207 size=700x495 on=page.jpg
2026-12-02 08:45:15 UTC  CROP  P29 P29_c02.jpg scan_box=766,1797,967,1842 size=700x157 on=G05
2026-12-02 08:45:16 UTC  CROP  P29 P29_c03.jpg scan_box=977,1794,1193,1846 size=700x169 on=G05
2026-12-02 08:45:16 UTC  CROP  P18 P18_c03.jpg scan_box=1219,1185,1328,1264 size=700x507 on=G03
2026-12-02 08:45:16 UTC  CROP  P34 P34_c03.jpg scan_box=578,2038,659,2104 size=700x570 on=G06
2026-12-02 08:45:16 UTC  CROP  P36 P36_c02.jpg scan_box=11,704,286,1083 size=508x700 on=page.jpg
2026-12-02 08:45:59 UTC  CROP  P37 P37_c02.jpg scan_box=250,863,594,1018 size=700x315 on=G03
2026-12-02 08:47:10 UTC  READINGS  places=27 letters=53 seen_sha256=69bfabf9ef46be7069775a6a4e14387930f809337853a0e292e79e76d3a189c7
2026-12-02 08:49:18 UTC  CROP  X01 X01_c01.jpg scan_box=158,367,552,457 size=700x160 on=G01
2026-12-02 08:51:50 UTC  APPLY  places=27 changed=14 page_sha256=ffed6ea3b2e4ef12110002a82ce805b3d803c56b51d3255c527a446d2b4b5f52 answers_sha256=5134ce3407cb17c9e7dbb1783f315468efc1db19a7d3e8cdcea20fde6825dbbf unknown_commands=0
2026-12-02 08:51:50 UTC  DONE  all conditions hold
2026-12-02 09:01:42 UTC  DONE  all conditions hold
```
