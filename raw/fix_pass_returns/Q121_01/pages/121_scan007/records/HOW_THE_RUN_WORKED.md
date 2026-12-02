# How the run worked: Q121_01_121_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_01_121_007

Page: cote 121, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:26 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=47
2026-12-02 09:06:32 UTC  CROP  P04 P04_c01.jpg scan_box=244,228,828,348 size=700x144
2026-12-02 09:06:32 UTC  CROP  P08 P08_c01.jpg scan_box=1017,336,1200,451 size=700x440
2026-12-02 09:06:32 UTC  CROP  P10 P10_c01.jpg scan_box=464,677,887,768 size=700x151
2026-12-02 09:06:33 UTC  CROP  P10 P10_c02.jpg scan_box=1035,667,1326,751 size=700x202
2026-12-02 09:06:33 UTC  CROP  P13 P13_c01.jpg scan_box=962,739,1275,849 size=700x246
2026-12-02 09:06:33 UTC  CROP  P14 P14_c01.jpg scan_box=582,830,1110,935 size=700x139
2026-12-02 09:06:33 UTC  CROP  P15 P15_c01.jpg scan_box=1062,934,1391,1012 size=700x166
2026-12-02 09:06:33 UTC  CROP  P16 P16_c01.jpg scan_box=586,1012,937,1114 size=700x203
2026-12-02 09:06:33 UTC  CROP  P17 P17_c01.jpg scan_box=995,1003,1547,1109 size=700x134
2026-12-02 09:06:33 UTC  CROP  P18 P18_c01.jpg scan_box=448,1108,713,1214 size=700x280
2026-12-02 09:06:34 UTC  CROP  P19 P19_c01.jpg scan_box=388,1285,772,1363 size=700x142
2026-12-02 09:06:34 UTC  CROP  P20 P20_c01.jpg scan_box=938,1265,1271,1356 size=700x191
2026-12-02 09:06:34 UTC  CROP  P21 P21_c01.jpg scan_box=285,1361,615,1446 size=700x180 on=G04
2026-12-02 09:06:34 UTC  CROP  P22 P22_c01.jpg scan_box=1158,1340,1364,1435 size=700x323 on=G04
2026-12-02 09:06:34 UTC  CROP  P23 P23_c01.jpg scan_box=296,1510,778,1710 size=700x290
2026-12-02 09:06:34 UTC  CROP  P23 P23_c02.jpg scan_box=855,1519,1525,1596 size=700x80
2026-12-02 09:06:34 UTC  CROP  P24 P24_c01.jpg scan_box=721,1612,982,1696 size=700x225
2026-12-02 09:06:35 UTC  CROP  P25 P25_c01.jpg scan_box=1167,1596,1536,1678 size=700x156
2026-12-02 09:06:35 UTC  CROP  P26 P26_c01.jpg scan_box=233,1719,660,1806 size=700x143 on=G05
2026-12-02 09:06:35 UTC  CROP  P28 P28_c01.jpg scan_box=1273,1657,1591,1733 size=700x167
2026-12-02 09:06:35 UTC  CROP  P32 P32_c01.jpg scan_box=453,1889,827,1984 size=700x178
2026-12-02 09:06:35 UTC  CROP  P35 P35_c01.jpg scan_box=1489,1936,1640,2012 size=700x352
2026-12-02 09:06:35 UTC  CROP  P37 P37_c01.jpg scan_box=462,1971,1006,2074 size=700x133
2026-12-02 09:06:36 UTC  CROP  P40 P40_c01.jpg scan_box=672,2053,792,2123 size=700x408
2026-12-02 09:06:36 UTC  CROP  P42 P42_c01.jpg scan_box=276,2185,388,2262 size=700x481
2026-12-02 09:06:36 UTC  CROP  P43 P43_c01.jpg scan_box=728,2173,845,2240 size=700x401
2026-12-02 09:06:36 UTC  CROP  P44 P44_c01.jpg scan_box=1434,2155,1599,2251 size=700x407
2026-12-02 09:06:36 UTC  CROP  P46 P46_c01.jpg scan_box=811,2224,1259,2310 size=700x134
2026-12-02 09:07:27 UTC  READINGS  places=26 letters=51 seen_sha256=672d2797a71f9b5b7c6a2d1edb40816dd46172810ca406f03ee687e8e935c808
2026-12-02 09:08:20 UTC  CROP  P17 P17_c02.jpg scan_box=278,1078,904,1171 size=700x104 on=G03
2026-12-02 09:08:20 UTC  CROP  P17 P17_c03.jpg scan_box=862,1077,1585,1165 size=700x85 on=G03
2026-12-02 09:09:45 UTC  APPLY  places=26 changed=12 page_sha256=9eddbd22ef4d61da0bd379da365db00259bf0d4e0bace3d5904d404485f67380 answers_sha256=b2f283325cc9de2fbb455846c2fdebbd8538fc4dd1debd7f0e2133e768fc2126 unknown_commands=0
2026-12-02 09:09:45 UTC  DONE  all conditions hold
2026-12-02 09:25:40 UTC  APPLY  places=26 changed=13 page_sha256=4934ac6ff5390bafd910cb9b6f011c0b8d35fbd1e81d1097dffd4799ffe68a4e answers_sha256=7bcd6bd5335f63b93b244b4556e96047f36c02501503abd413b2b5ea921a40d5 unknown_commands=0
2026-12-02 09:25:41 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:25:53 UTC  CROP  X01 X01_c01.jpg scan_box=396,749,641,873 size=700x354 on=G02
2026-12-02 09:26:10 UTC  APPLY  places=26 changed=13 page_sha256=4934ac6ff5390bafd910cb9b6f011c0b8d35fbd1e81d1097dffd4799ffe68a4e answers_sha256=7bcd6bd5335f63b93b244b4556e96047f36c02501503abd413b2b5ea921a40d5 unknown_commands=0
2026-12-02 09:26:10 UTC  DONE  all conditions hold
2026-12-02 09:30:30 UTC  APPLY  places=26 changed=13 page_sha256=4934ac6ff5390bafd910cb9b6f011c0b8d35fbd1e81d1097dffd4799ffe68a4e answers_sha256=7bcd6bd5335f63b93b244b4556e96047f36c02501503abd413b2b5ea921a40d5 unknown_commands=0
2026-12-02 09:30:30 UTC  DONE  all conditions hold
2026-12-02 09:32:13 UTC  DONE  all conditions hold
```
