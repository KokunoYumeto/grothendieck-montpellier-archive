# How the run worked: QA08A_34_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_047

Page: cote 34, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:33:56 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=0
2026-12-01 12:34:13 UTC  CROP  P01 P01_c01.jpg scan_box=855,64,1082,151 size=700x268
2026-12-01 12:34:14 UTC  CROP  P02 P02_c01.jpg scan_box=818,158,1043,241 size=700x258
2026-12-01 12:34:14 UTC  CROP  P04 P04_c01.jpg scan_box=1092,291,1426,397 size=700x222
2026-12-01 12:34:15 UTC  CROP  P04 P04_c02.jpg scan_box=1440,278,1655,366 size=700x287
2026-12-01 12:34:15 UTC  CROP  P05 P05_c01.jpg scan_box=263,414,493,487 size=700x222
2026-12-01 12:34:16 UTC  CROP  P06 P06_c01.jpg scan_box=526,418,643,490 size=700x431
2026-12-01 12:34:17 UTC  CROP  P08 P08_c01.jpg scan_box=682,597,859,679 size=700x324
2026-12-01 12:34:31 UTC  CROP  P11 P11_c01.jpg scan_box=1058,812,1277,864 size=700x166
2026-12-01 12:34:32 UTC  CROP  P12 P12_c01.jpg scan_box=1261,846,1421,909 size=700x276
2026-12-01 12:34:33 UTC  CROP  P13 P13_c01.jpg scan_box=1439,832,1522,891 size=700x498
2026-12-01 12:34:33 UTC  CROP  P16 P16_c01.jpg scan_box=1051,911,1140,971 size=700x472
2026-12-01 12:34:34 UTC  CROP  P17 P17_c01.jpg scan_box=1408,911,1485,973 size=700x564
2026-12-01 12:34:34 UTC  CROP  P19 P19_c01.jpg scan_box=698,1010,896,1083 size=700x258
2026-12-01 12:34:35 UTC  CROP  P21 P21_c01.jpg scan_box=232,1126,512,1195 size=700x172
2026-12-01 12:34:47 UTC  CROP  P23 P23_c01.jpg scan_box=622,1343,908,1437 size=700x230 on=G04
2026-12-01 12:34:48 UTC  CROP  P23 P23_c02.jpg scan_box=800,1588,1400,1704 size=700x135 on=G04
2026-12-01 12:34:48 UTC  CROP  P23 P23_c03.jpg scan_box=562,1740,1096,1860 size=700x157 on=G04
2026-12-01 12:34:49 UTC  CROP  P23 P23_c04.jpg scan_box=1026,1689,1335,1770 size=700x183 on=G04
2026-12-01 12:34:49 UTC  CROP  P24 P24_c01.jpg scan_box=633,1919,914,2014 size=700x237
2026-12-01 12:34:50 UTC  CROP  P24 P24_c02.jpg scan_box=1133,1925,1549,2012 size=700x146
2026-12-01 12:34:50 UTC  CROP  P03 P03_c01.jpg scan_box=881,170,1660,247 size=700x69 on=page.jpg
2026-12-01 12:35:02 UTC  CROP  P10 P10_c01.jpg scan_box=504,737,926,803 size=700x109
2026-12-01 12:35:02 UTC  CROP  P09 P09_c01.jpg scan_box=1250,578,1445,644 size=700x237
2026-12-01 12:35:03 UTC  CROP  P15 P15_c01.jpg scan_box=823,934,1038,986 size=700x169
2026-12-01 12:35:03 UTC  CROP  P23 P23_c05.jpg scan_box=310,1425,848,1534 size=700x142 on=G04
2026-12-01 12:35:04 UTC  CROP  P23 P23_c06.jpg scan_box=1098,1306,1476,1396 size=700x167 on=G04
2026-12-01 12:35:04 UTC  CROP  P10 P10_c02.jpg scan_box=217,808,555,861 size=700x110 on=G03
2026-12-01 12:36:00 UTC  READINGS  places=24 letters=41 seen_sha256=91488c9e4caef6b5c8ac85b731d4477cb154635a2014775e9192709b328e2615
2026-12-01 12:36:15 UTC  CROP  P11 P11_c02.jpg scan_box=762,1695,993,1775 size=700x242 on=G04
2026-12-01 12:36:15 UTC  CROP  P08 P08_c02.jpg scan_box=858,553,1204,616 size=700x127
2026-12-01 12:36:16 UTC  CROP  P23 P23_c07.jpg scan_box=277,1455,852,1587 size=700x161 on=G04
2026-12-01 12:36:16 UTC  CROP  P23 P23_c08.jpg scan_box=820,1446,1548,1590 size=700x138 on=G04
2026-12-01 12:36:17 UTC  CROP  P23 P23_c09.jpg scan_box=277,1597,791,1745 size=700x202 on=G04
2026-12-01 12:36:17 UTC  CROP  P24 P24_c03.jpg scan_box=277,1916,652,2013 size=700x181 on=G04
2026-12-01 12:37:08 UTC  APPLY  places=24 changed=8 page_sha256=c8ee543dded254860c6247019760b8dc84fd4ee00225d59975c100e8ad9fcdc7 answers_sha256=a324283d9b41a64d0d6046a099eba8fc232a7e939b66ad2837dbc963e95e6a44 unknown_commands=0
2026-12-01 12:37:22 UTC  APPLY  places=24 changed=8 page_sha256=5364d758be2176093a69e7958aa2552ed10ee427417b1ad08328bcb50cf700f0 answers_sha256=be182bc4e1e6d3e158d44e48fa1bfdb6fa09657d9ee163b4467f60a4c15115d6 unknown_commands=0
2026-12-01 12:37:41 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
