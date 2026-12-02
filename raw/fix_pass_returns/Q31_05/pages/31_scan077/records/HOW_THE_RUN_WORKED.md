# How the run worked: Q31_05_31_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_05_31_077

Page: cote 31, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 12 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 26 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:19 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=40
2026-12-02 08:19:02 UTC  CROP  P02 P02_c01.jpg scan_box=517,127,750,179 size=700x156
2026-12-02 08:19:02 UTC  CROP  P06 P06_c01.jpg scan_box=984,200,1282,266 size=700x155
2026-12-02 08:19:02 UTC  CROP  P07 P07_c01.jpg scan_box=1325,205,1591,270 size=700x171
2026-12-02 08:19:03 UTC  CROP  P09 P09_c01.jpg scan_box=1183,294,1295,351 size=700x356
2026-12-02 08:19:03 UTC  CROP  P10 P10_c01.jpg scan_box=340,459,597,546 size=700x237
2026-12-02 08:19:03 UTC  CROP  P11 P11_c01.jpg scan_box=617,412,826,524 size=700x375
2026-12-02 08:19:03 UTC  CROP  P13 P13_c01.jpg scan_box=352,563,677,663 size=700x215
2026-12-02 08:19:03 UTC  CROP  P15 P15_c01.jpg scan_box=539,675,891,756 size=700x161
2026-12-02 08:19:03 UTC  CROP  P18 P18_c01.jpg scan_box=837,907,1044,1004 size=700x328
2026-12-02 08:19:04 UTC  CROP  P19 P19_c01.jpg scan_box=1354,917,1606,996 size=700x219
2026-12-02 08:19:04 UTC  CROP  P20 P20_c01.jpg scan_box=664,1073,745,1135 size=700x536
2026-12-02 08:19:04 UTC  CROP  P21 P21_c01.jpg scan_box=757,1059,929,1153 size=700x383
2026-12-02 08:19:04 UTC  CROP  P22 P22_c01.jpg scan_box=1321,1177,1498,1250 size=700x289
2026-12-02 08:19:04 UTC  CROP  P24 P24_c01.jpg scan_box=1330,1271,1409,1344 size=700x647
2026-12-02 08:19:05 UTC  CROP  P28 P28_c01.jpg scan_box=1239,1538,1645,1666 size=700x221
2026-12-02 08:19:05 UTC  CROP  P29 P29_c01.jpg scan_box=1134,1555,1649,1683 size=700x174
2026-12-02 08:19:05 UTC  CROP  P30 P30_c01.jpg scan_box=1460,1692,1649,1792 size=700x370
2026-12-02 08:19:05 UTC  CROP  P31 P31_c01.jpg scan_box=405,1771,691,1826 size=700x135
2026-12-02 08:19:05 UTC  CROP  P31 P31_c02.jpg scan_box=899,1767,1211,1828 size=700x137
2026-12-02 08:19:05 UTC  CROP  P32 P32_c01.jpg scan_box=489,1916,688,1987 size=700x250
2026-12-02 08:19:06 UTC  CROP  P33 P33_c01.jpg scan_box=770,1889,929,1964 size=700x330
2026-12-02 08:19:06 UTC  CROP  P33 P33_c02.jpg scan_box=928,1873,1248,1964 size=700x199
2026-12-02 08:19:06 UTC  CROP  P37 P37_c01.jpg scan_box=1013,1967,1254,2057 size=700x261
2026-12-02 08:19:06 UTC  CROP  P38 P38_c01.jpg scan_box=522,2049,760,2125 size=700x224
2026-12-02 08:19:06 UTC  CROP  P38 P38_c02.jpg scan_box=866,2052,1139,2156 size=700x267
2026-12-02 08:19:07 UTC  CROP  P39 P39_c01.jpg scan_box=1289,2047,1481,2120 size=700x266
2026-12-02 08:19:07 UTC  CROP  P40 P40_c01.jpg scan_box=1468,2043,1571,2103 size=700x408
2026-12-02 08:20:31 UTC  CROP  P07 P07_c02.jpg scan_box=314,279,495,344 size=700x251 on=G01
2026-12-02 08:20:31 UTC  CROP  P21 P21_c02.jpg scan_box=970,972,1625,1070 size=700x105 on=G03
2026-12-02 08:20:31 UTC  CROP  P28 P28_c02.jpg scan_box=819,1598,1142,1708 size=700x238 on=G05
2026-12-02 08:20:31 UTC  CROP  P29 P29_c02.jpg scan_box=376,1663,1249,1756 size=700x75 on=G05
2026-12-02 08:20:32 UTC  CROP  P31 P31_c03.jpg scan_box=384,1821,1083,1887 size=700x66 on=G06
2026-12-02 08:21:31 UTC  READINGS  places=31 letters=60 seen_sha256=fa3e897084f5793b1d20245d69295493041fa12ae32c0ab750dac115261961fd
2026-12-02 08:22:21 UTC  CROP  X01 X01_c01.jpg scan_box=979,204,1275,263 size=700x140 on=G01
2026-12-02 08:22:21 UTC  CROP  X02 X02_c01.jpg scan_box=963,531,1128,671 size=700x594 on=G01
2026-12-02 08:22:21 UTC  CROP  X03 X03_c01.jpg scan_box=399,1971,898,2071 size=700x140 on=G06
2026-12-02 08:24:18 UTC  APPLY  places=31 changed=13 page_sha256=9f970b6d8c4649b30b705087ce99e425f0a5ce85f3db65e22291e1582ec4ed9f answers_sha256=d457f0c5800b463de66f6139b30ed9e6bc611b4cdb59f72848f7ee93b443f382 unknown_commands=0
2026-12-02 08:24:19 UTC  DONE  all conditions hold
2026-12-02 09:03:04 UTC  DONE  all conditions hold
```
