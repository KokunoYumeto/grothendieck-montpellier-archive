# How the run worked: Q80_08_80_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_08_80_049

Page: cote 80, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:45 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=32
2026-12-02 11:42:49 UTC  CROP  P01 P01_c01.jpg scan_box=586,169,663,229 size=700x545
2026-12-02 11:42:49 UTC  CROP  P03 P03_c01.jpg scan_box=269,218,774,319 size=700x140
2026-12-02 11:42:49 UTC  CROP  P04 P04_c01.jpg scan_box=1272,241,1507,350 size=700x325
2026-12-02 11:42:49 UTC  CROP  P06 P06_c01.jpg scan_box=1155,364,1216,429 size=657x700
2026-12-02 11:42:50 UTC  CROP  P07 P07_c01.jpg scan_box=1201,340,1327,427 size=700x483
2026-12-02 11:42:50 UTC  CROP  P12 P12_c01.jpg scan_box=1401,535,1535,663 size=700x669
2026-12-02 11:42:50 UTC  CROP  P13 P13_c01.jpg scan_box=1489,597,1661,702 size=700x427
2026-12-02 11:42:50 UTC  CROP  P14 P14_c01.jpg scan_box=429,559,642,721 size=700x532
2026-12-02 11:42:50 UTC  CROP  P15 P15_c01.jpg scan_box=263,523,591,696 size=700x369
2026-12-02 11:42:50 UTC  CROP  P16 P16_c01.jpg scan_box=288,506,500,621 size=700x380
2026-12-02 11:42:51 UTC  CROP  P18 P18_c01.jpg scan_box=899,799,1013,887 size=700x540
2026-12-02 11:42:51 UTC  CROP  P25 P25_c01.jpg scan_box=653,1367,864,1497 size=700x431
2026-12-02 11:42:51 UTC  CROP  P27 P27_c01.jpg scan_box=868,1568,947,1680 size=494x700
2026-12-02 11:42:51 UTC  CROP  P29 P29_c01.jpg scan_box=1054,1905,1395,1995 size=700x185
2026-12-02 11:42:51 UTC  CROP  P31 P31_c01.jpg scan_box=1115,2010,1533,2125 size=700x193
2026-12-02 11:42:51 UTC  CROP  P32 P32_c01.jpg scan_box=812,2143,921,2218 size=700x482
2026-12-02 11:42:51 UTC  CROP  P33 P33_c01.jpg scan_box=1322,2026,1497,2162 size=700x544
2026-12-02 11:42:52 UTC  CROP  P35 P35_c01.jpg scan_box=937,2204,1438,2293 size=700x124
2026-12-02 11:42:52 UTC  CROP  P36 P36_c01.jpg scan_box=22,751,369,1124 size=651x700 on=G02
2026-12-02 11:42:52 UTC  CROP  P36 P36_c02.jpg scan_box=29,853,494,1557 size=462x700 on=G03
2026-12-02 11:42:52 UTC  CROP  P37 P37_c01.jpg scan_box=33,1216,498,1750 size=610x700 on=G03
2026-12-02 11:42:52 UTC  CROP  P37 P37_c02.jpg scan_box=36,1447,615,1923 size=700x575
2026-12-02 11:42:53 UTC  CROP  P05 P05_c01.jpg scan_box=955,337,1085,387 size=700x269
2026-12-02 11:42:53 UTC  CROP  P09 P09_c01.jpg scan_box=902,438,1081,514 size=700x297
2026-12-02 11:42:53 UTC  CROP  P23 P23_c01.jpg scan_box=262,1103,745,1213 size=700x159
2026-12-02 11:42:53 UTC  CROP  P24 P24_c01.jpg scan_box=1219,1223,1619,1337 size=700x200
2026-12-02 11:42:53 UTC  CROP  P26 P26_c01.jpg scan_box=162,1518,615,1634 size=700x179
2026-12-02 11:42:53 UTC  CROP  P28 P28_c01.jpg scan_box=1280,1782,1463,1880 size=700x375
2026-12-02 11:44:16 UTC  CROP  P12 P12_c02.jpg scan_box=1023,576,1425,674 size=700x171
2026-12-02 11:46:08 UTC  READINGS  places=26 letters=52 seen_sha256=57c146719ab39be59736b4f829571dada5ad632418ca1ce11e37c3cdb477504b
2026-12-02 11:48:51 UTC  CROP  X01 X01_c01.jpg scan_box=208,153,354,275 size=700x585 on=G01
2026-12-02 11:48:51 UTC  CROP  X02 X02_c01.jpg scan_box=1414,1892,1631,2008 size=700x374 on=G04
2026-12-02 11:54:38 UTC  APPLY  places=26 changed=8 page_sha256=5e57f39de77df4d58b8e632dffcdeb6a79d8027362a92abfa25d65de39109951 answers_sha256=a7b06e29d8283e458345a6a66c26c23787e123bf24c5fbbd446091d401944fa9 unknown_commands=0
2026-12-02 11:54:38 UTC  DONE  all conditions hold
2026-12-02 12:10:47 UTC  DONE  all conditions hold
```
