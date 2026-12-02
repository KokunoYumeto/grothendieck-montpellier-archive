# How the run worked: Q161x3_04_161-3_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_04_161-3_024

Page: cote 161-3, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:46 UTC  PLACES  places=27 pictures=3 his=0 placed_by_map=37
2026-12-02 08:51:40 UTC  CROP  P01 P01_c01.jpg scan_box=259,156,379,210 size=700x315
2026-12-02 08:51:40 UTC  CROP  P03 P03_c01.jpg scan_box=399,156,596,245 size=700x316
2026-12-02 08:51:40 UTC  CROP  P04 P04_c01.jpg scan_box=392,252,816,325 size=700x121
2026-12-02 08:51:41 UTC  CROP  P05 P05_c01.jpg scan_box=940,216,1111,288 size=700x295
2026-12-02 08:51:41 UTC  CROP  P06 P06_c01.jpg scan_box=1482,197,1598,281 size=700x507
2026-12-02 08:51:41 UTC  CROP  P07 P07_c01.jpg scan_box=1005,255,1245,350 size=700x277
2026-12-02 08:51:41 UTC  CROP  P07 P07_c02.jpg scan_box=1274,243,1414,327 size=700x420
2026-12-02 08:51:41 UTC  CROP  P08 P08_c01.jpg scan_box=384,351,842,434 size=700x127
2026-12-02 08:51:41 UTC  CROP  P09 P09_c01.jpg scan_box=1206,319,1400,402 size=700x299
2026-12-02 08:51:42 UTC  CROP  P10 P10_c01.jpg scan_box=998,388,1384,482 size=700x170
2026-12-02 08:51:42 UTC  CROP  P10 P10_c02.jpg scan_box=1375,373,1712,461 size=700x183
2026-12-02 08:51:42 UTC  CROP  P10 P10_c03.jpg scan_box=1378,477,1712,561 size=700x176
2026-12-02 08:51:42 UTC  CROP  P11 P11_c01.jpg scan_box=1144,540,1711,615 size=700x93
2026-12-02 08:51:42 UTC  CROP  P13 P13_c01.jpg scan_box=874,607,1516,698 size=700x99
2026-12-02 08:51:42 UTC  CROP  P15 P15_c01.jpg scan_box=1204,664,1424,724 size=700x191
2026-12-02 08:51:42 UTC  CROP  P17 P17_c01.jpg scan_box=206,886,291,950 size=700x527
2026-12-02 08:51:43 UTC  CROP  P18 P18_c01.jpg scan_box=622,862,1109,1040 size=700x256
2026-12-02 08:52:18 UTC  CROP  P19 P19_c01.jpg scan_box=294,1072,548,1158 size=700x237
2026-12-02 08:52:18 UTC  CROP  P20 P20_c01.jpg scan_box=437,1120,614,1178 size=700x229
2026-12-02 08:52:18 UTC  CROP  P21 P21_c01.jpg scan_box=820,1063,1072,1152 size=700x247
2026-12-02 08:52:18 UTC  CROP  P22 P22_c01.jpg scan_box=486,1143,614,1213 size=700x383
2026-12-02 08:52:18 UTC  CROP  P23 P23_c01.jpg scan_box=1580,1063,1697,1129 size=700x395
2026-12-02 08:52:18 UTC  CROP  P24 P24_c01.jpg scan_box=637,1171,916,1257 size=700x216
2026-12-02 08:52:18 UTC  CROP  P25 P25_c01.jpg scan_box=390,1249,731,1335 size=700x177
2026-12-02 08:52:19 UTC  CROP  P28 P28_c01.jpg scan_box=663,1453,970,1545 size=700x210
2026-12-02 08:52:19 UTC  CROP  P33 P33_c01.jpg scan_box=399,1735,722,1814 size=700x171
2026-12-02 08:52:19 UTC  CROP  P34 P34_c01.jpg scan_box=768,1759,1087,1830 size=700x156
2026-12-02 08:52:19 UTC  CROP  P35 P35_c01.jpg scan_box=777,1864,1052,1977 size=700x288
2026-12-02 08:52:19 UTC  CROP  P36 P36_c01.jpg scan_box=387,2110,581,2177 size=700x242
2026-12-02 08:52:19 UTC  CROP  P37 P37_c01.jpg scan_box=1215,2126,1384,2204 size=700x323
2026-12-02 08:52:46 UTC  CROP  P10 P10_c04.jpg scan_box=1102,455,1706,559 size=700x121
2026-12-02 08:52:46 UTC  CROP  P08 P08_c02.jpg scan_box=186,442,866,629 size=700x192
2026-12-02 08:53:41 UTC  READINGS  places=27 letters=54 seen_sha256=2104fefb80bf56b81dff0a07c2cdfba9622c3edfb04e1c2968de0e9355b82b57
2026-12-02 08:55:06 UTC  CROP  X01 X01_c01.jpg scan_box=1492,1439,1640,1511 size=700x341 on=G02
2026-12-02 08:56:41 UTC  APPLY  places=27 changed=7 page_sha256=bdb8ff343873e2cb4c7b53ed68c5c8519ac62f2d3273fa3922cadc7e4bbcfa21 answers_sha256=f125b6aad8c9263abeaf4d0c88d33086a2c21f6f199e743344f2b9d1c76a837e unknown_commands=0
2026-12-02 08:56:41 UTC  DONE  all conditions hold
2026-12-02 09:18:13 UTC  DONE  all conditions hold
```
