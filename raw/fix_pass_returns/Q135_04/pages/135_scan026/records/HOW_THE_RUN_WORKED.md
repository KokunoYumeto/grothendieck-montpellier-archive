# How the run worked: Q135_04_135_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_04_135_026

Page: cote 135, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 9 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SENSE | 3 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 26 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 21 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:20:39 UTC  PLACES  places=36 pictures=7 his=0 placed_by_map=34
2026-12-02 09:23:30 UTC  CROP  P01 P01_c01.jpg scan_box=237,70,851,138 size=700x78
2026-12-02 09:23:31 UTC  CROP  P01 P01_c02.jpg scan_box=1021,79,1661,159 size=700x88
2026-12-02 09:23:31 UTC  CROP  P03 P03_c01.jpg scan_box=873,205,1355,275 size=700x102
2026-12-02 09:23:31 UTC  CROP  P04 P04_c01.jpg scan_box=1283,218,1651,306 size=700x167
2026-12-02 09:23:31 UTC  CROP  P05 P05_c01.jpg scan_box=463,425,598,498 size=700x379
2026-12-02 09:23:31 UTC  CROP  P06 P06_c01.jpg scan_box=777,440,933,508 size=700x305
2026-12-02 09:23:31 UTC  CROP  P07 P07_c01.jpg scan_box=252,481,571,552 size=700x156
2026-12-02 09:23:32 UTC  CROP  P08 P08_c01.jpg scan_box=515,547,631,622 size=700x453
2026-12-02 09:23:32 UTC  CROP  P09 P09_c01.jpg scan_box=837,623,1279,687 size=700x101
2026-12-02 09:23:32 UTC  CROP  P10 P10_c01.jpg scan_box=1318,588,1667,653 size=700x130
2026-12-02 09:23:32 UTC  CROP  P11 P11_c01.jpg scan_box=914,700,1340,758 size=700x95
2026-12-02 09:23:32 UTC  CROP  P12 P12_c01.jpg scan_box=255,748,506,835 size=700x243
2026-12-02 09:23:32 UTC  CROP  P13 P13_c01.jpg scan_box=1460,731,1653,804 size=700x265
2026-12-02 09:23:32 UTC  CROP  P14 P14_c01.jpg scan_box=698,837,1135,948 size=700x178
2026-12-02 09:23:33 UTC  CROP  P15 P15_c01.jpg scan_box=1373,948,1481,1008 size=700x389
2026-12-02 09:23:33 UTC  CROP  P16 P16_c01.jpg scan_box=794,988,970,1076 size=700x350
2026-12-02 09:23:33 UTC  CROP  P16 P16_c02.jpg scan_box=1253,991,1618,1089 size=700x188
2026-12-02 09:23:33 UTC  CROP  P17 P17_c01.jpg scan_box=718,1089,862,1169 size=700x389
2026-12-02 09:23:33 UTC  CROP  P18 P18_c01.jpg scan_box=1499,1075,1665,1172 size=700x409
2026-12-02 09:23:33 UTC  CROP  P19 P19_c01.jpg scan_box=836,1181,1022,1244 size=700x237
2026-12-02 09:23:34 UTC  CROP  P20 P20_c01.jpg scan_box=1344,1178,1552,1250 size=700x242
2026-12-02 09:23:34 UTC  CROP  P21 P21_c01.jpg scan_box=563,1314,975,1379 size=700x110
2026-12-02 09:23:34 UTC  CROP  P22 P22_c01.jpg scan_box=712,1439,981,1541 size=700x265
2026-12-02 09:23:34 UTC  CROP  P23 P23_c01.jpg scan_box=1229,1518,1540,1595 size=700x173
2026-12-02 09:23:34 UTC  CROP  P24 P24_c01.jpg scan_box=541,1619,867,1688 size=700x148
2026-12-02 09:23:34 UTC  CROP  P24 P24_c02.jpg scan_box=857,1607,1423,1686 size=700x98
2026-12-02 09:23:34 UTC  CROP  P25 P25_c01.jpg scan_box=1119,1674,1392,1761 size=700x223
2026-12-02 09:23:35 UTC  CROP  P27 P27_c01.jpg scan_box=690,1822,1089,1912 size=700x158
2026-12-02 09:23:35 UTC  CROP  P28 P28_c01.jpg scan_box=789,1943,1125,2034 size=700x190
2026-12-02 09:23:35 UTC  CROP  P29 P29_c01.jpg scan_box=468,2036,1025,2095 size=700x74
2026-12-02 09:23:35 UTC  CROP  P30 P30_c01.jpg scan_box=1367,2026,1495,2085 size=700x323
2026-12-02 09:23:35 UTC  CROP  P31 P31_c01.jpg scan_box=1079,2081,1267,2156 size=700x279
2026-12-02 09:23:35 UTC  CROP  P32 P32_c01.jpg scan_box=1072,2162,1232,2221 size=700x258
2026-12-02 09:23:36 UTC  CROP  P33 P33_c01.jpg scan_box=1118,2235,1252,2317 size=700x428
2026-12-02 09:23:36 UTC  CROP  P38 P38_c01.jpg scan_box=1167,1748,1664,2012 size=700x372 on=G06
2026-12-02 09:27:01 UTC  READINGS  places=36 letters=72 seen_sha256=d1fd51617ed8aef5564bc6cefaef243d439ea057fe035a640c7e2a6be019ab33
2026-12-02 09:30:19 UTC  CROP  P01 P01_c03.jpg scan_box=1284,54,1660,154 size=700x186
2026-12-02 09:30:19 UTC  CROP  P03 P03_c02.jpg scan_box=698,208,1310,319 size=700x127
2026-12-02 09:30:19 UTC  CROP  P04 P04_c02.jpg scan_box=1158,216,1611,306 size=700x139
2026-12-02 09:30:19 UTC  CROP  P10 P10_c02.jpg scan_box=1466,590,1674,734 size=700x485 on=page.jpg
2026-12-02 09:30:19 UTC  CROP  P19 P19_c02.jpg scan_box=919,1180,1085,1250 size=700x295
2026-12-02 09:30:19 UTC  CROP  P28 P28_c02.jpg scan_box=938,1956,1117,2025 size=700x270
2026-12-02 09:30:19 UTC  CROP  P34 P34_c01.jpg scan_box=1263,2240,1640,2325 size=700x158
2026-12-02 09:30:20 UTC  CROP  P36 P36_c01.jpg scan_box=1170,1840,1660,2013 size=700x247 on=G06
2026-12-02 09:30:20 UTC  CROP  X01 X01_c01.jpg scan_box=258,545,522,616 size=700x188 on=G03
2026-12-02 09:31:17 UTC  CROP  X02 X02_c01.jpg scan_box=1188,251,1576,300 size=700x88 on=G01
2026-12-02 09:34:43 UTC  APPLY  places=36 changed=14 page_sha256=db7b32863da28928f51ebb708768eebe8dfe8a5d47f0dedf15a5848ee502fec9 answers_sha256=6fa52401bb13c695693c93372a27a36d4d00eda0bf704d4006461a44d1fa1ed2 unknown_commands=0
2026-12-02 09:34:43 UTC  DONE  all conditions hold
2026-12-02 09:37:27 UTC  DONE  all conditions hold
```
