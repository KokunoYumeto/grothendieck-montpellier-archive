# How the run worked: Q107_01_107_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_01_107_014

Page: cote 107, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:29:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 7.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:07 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=29
2026-12-02 11:43:10 UTC  CROP  P01 P01_c01.jpg scan_box=599,217,848,323 size=700x298
2026-12-02 11:43:10 UTC  CROP  P01 P01_c02.jpg scan_box=1106,230,1398,346 size=700x278
2026-12-02 11:43:10 UTC  CROP  P03 P03_c01.jpg scan_box=872,559,991,624 size=700x382 on=G02
2026-12-02 11:43:10 UTC  CROP  P04 P04_c01.jpg scan_box=256,634,435,724 size=700x352 on=G02
2026-12-02 11:43:11 UTC  CROP  P05 P05_c01.jpg scan_box=1602,868,1982,982 size=700x210 on=G03
2026-12-02 11:43:11 UTC  CROP  P05 P05_c02.jpg scan_box=1082,881,1230,967 size=700x407 on=G03
2026-12-02 11:43:11 UTC  CROP  P06 P06_c01.jpg scan_box=226,952,520,1085 size=700x317 on=G03
2026-12-02 11:43:11 UTC  CROP  P07 P07_c01.jpg scan_box=1637,979,1906,1080 size=700x263 on=G03
2026-12-02 11:43:11 UTC  CROP  P08 P08_c01.jpg scan_box=1978,1004,2209,1155 size=700x458 on=G03
2026-12-02 11:43:12 UTC  CROP  P09 P09_c01.jpg scan_box=984,1122,1175,1206 size=700x308
2026-12-02 11:43:12 UTC  CROP  P10 P10_c01.jpg scan_box=1531,1122,1825,1194 size=700x171
2026-12-02 11:43:12 UTC  CROP  P12 P12_c01.jpg scan_box=421,1180,996,1269 size=700x108
2026-12-02 11:43:12 UTC  CROP  P12 P12_c02.jpg scan_box=226,1266,736,1348 size=700x113
2026-12-02 11:43:13 UTC  CROP  P15 P15_c01.jpg scan_box=644,1353,1136,1473 size=700x171 on=G04
2026-12-02 11:43:13 UTC  CROP  P16 P16_c01.jpg scan_box=774,1565,1230,1679 size=700x175
2026-12-02 11:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=1913,1736,2098,1814 size=700x295 on=G05
2026-12-02 11:43:17 UTC  CROP  P18 P18_c01.jpg scan_box=808,1697,1400,1782 size=700x101
2026-12-02 11:43:18 UTC  CROP  P21 P21_c01.jpg scan_box=1182,1875,1357,1958 size=700x332
2026-12-02 11:43:18 UTC  CROP  P23 P23_c01.jpg scan_box=1291,1984,1784,2077 size=700x132
2026-12-02 11:43:19 UTC  CROP  P24 P24_c01.jpg scan_box=647,2070,1011,2185 size=700x221
2026-12-02 11:43:19 UTC  CROP  P26 P26_c01.jpg scan_box=694,2174,1277,2271 size=700x116
2026-12-02 11:43:19 UTC  CROP  P28 P28_c01.jpg scan_box=988,2348,1346,2474 size=700x246
2026-12-02 11:43:19 UTC  CROP  P29 P29_c01.jpg scan_box=712,2619,1136,2819 size=700x330
2026-12-02 11:43:20 UTC  CROP  P30 P30_c01.jpg scan_box=1669,494,2180,599 size=700x144 on=G02
2026-12-02 11:44:43 UTC  CROP  P31 P31_c01.jpg scan_box=840,1451,1005,1567 size=700x492 on=G04
2026-12-02 11:44:44 UTC  CROP  P04 P04_c02.jpg scan_box=846,618,1124,792 size=700x438 on=G02
2026-12-02 11:46:09 UTC  READINGS  places=25 letters=49 seen_sha256=6b1b228f15f22ec9aeb4c5b24873ddcc728febebe4bac007abf098b80d7c3ff3
2026-12-02 11:49:47 UTC  CROP  P30 P30_c02.jpg scan_box=1501,643,1978,720 size=700x113 on=G02
2026-12-02 11:49:48 UTC  CROP  P04 P04_c03.jpg scan_box=1084,656,1202,711 size=700x326 on=G02
2026-12-02 11:49:48 UTC  CROP  P15 P15_c02.jpg scan_box=268,1405,395,1478 size=700x402 on=G04
2026-12-02 11:49:48 UTC  CROP  P13 P13_c01.jpg scan_box=1408,1228,1686,1319 size=700x229
2026-12-02 11:49:48 UTC  CROP  P01 P01_c03.jpg scan_box=388,113,481,212 size=658x700
2026-12-02 11:55:14 UTC  APPLY-STOPPED  row P30: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\margin{le signe $!$ signifie : foncteurs commutant aux $\varprojl
2026-12-02 11:55:46 UTC  APPLY  places=25 changed=19 page_sha256=68fef45bbd3fb2f9005622cffc249f8bcffd7856285a8502881e8932dc8d5b38 answers_sha256=f599c04684287e4623d16ab85ec20c50d95034971d616d394d2cf766ea668f99 unknown_commands=1
2026-12-02 11:55:46 UTC  DONE  all conditions hold
2026-12-02 11:57:42 UTC  APPLY  places=25 changed=19 page_sha256=634df1067b5635923c86b0710702d104c3dc975c2bc36d5807798b79ad009c55 answers_sha256=02d336959a09c19a5d8a9fee03166e3635390663c15a07516eece7691c4a4663 unknown_commands=0
2026-12-02 11:57:42 UTC  DONE  all conditions hold
2026-12-02 12:29:49 UTC  DONE  all conditions hold
```
