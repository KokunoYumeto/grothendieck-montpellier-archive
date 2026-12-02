# How the run worked: Q27_06_27_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_06_27_037

Page: cote 27, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:47 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=29
2026-12-02 09:11:17 UTC  CROP  P01 P01_c01.jpg scan_box=233,41,540,149 size=700x246
2026-12-02 09:11:17 UTC  CROP  P01 P01_c02.jpg scan_box=591,37,849,161 size=700x336
2026-12-02 09:11:17 UTC  CROP  P04 P04_c01.jpg scan_box=730,279,989,346 size=700x181
2026-12-02 09:11:18 UTC  CROP  P06 P06_c01.jpg scan_box=505,584,750,677 size=700x266
2026-12-02 09:11:18 UTC  CROP  P06 P06_c02.jpg scan_box=768,599,1002,681 size=700x245
2026-12-02 09:11:18 UTC  CROP  P09 P09_c01.jpg scan_box=1372,710,1622,786 size=700x213
2026-12-02 09:11:18 UTC  CROP  P10 P10_c01.jpg scan_box=895,915,976,1014 size=573x700
2026-12-02 09:11:18 UTC  CROP  P11 P11_c01.jpg scan_box=302,1080,434,1132 size=700x276
2026-12-02 09:11:18 UTC  CROP  P12 P12_c01.jpg scan_box=626,1139,893,1193 size=700x142
2026-12-02 09:11:19 UTC  CROP  P13 P13_c01.jpg scan_box=863,1202,946,1272 size=700x590
2026-12-02 09:11:19 UTC  CROP  P14 P14_c01.jpg scan_box=1007,1183,1086,1263 size=691x700
2026-12-02 09:11:19 UTC  CROP  P15 P15_c01.jpg scan_box=300,1335,554,1429 size=700x259
2026-12-02 09:11:19 UTC  CROP  P16 P16_c01.jpg scan_box=690,1316,1148,1396 size=700x122
2026-12-02 09:11:19 UTC  CROP  P17 P17_c01.jpg scan_box=491,1567,598,1670 size=700x674
2026-12-02 09:11:19 UTC  CROP  P20 P20_c01.jpg scan_box=161,1633,418,1825 size=700x523
2026-12-02 09:11:20 UTC  CROP  P22 P22_c01.jpg scan_box=1401,1667,1533,1758 size=700x483
2026-12-02 09:11:20 UTC  CROP  P23 P23_c01.jpg scan_box=620,1724,1143,1881 size=700x210
2026-12-02 09:11:20 UTC  CROP  P28 P28_c01.jpg scan_box=1263,1930,1469,2022 size=700x313
2026-12-02 09:11:20 UTC  CROP  P29 P29_c01.jpg scan_box=1451,1932,1569,1995 size=700x374
2026-12-02 09:11:20 UTC  CROP  P30 P30_c01.jpg scan_box=34,1197,228,1463 size=511x700 on=G03
2026-12-02 09:11:20 UTC  CROP  P32 P32_c01.jpg scan_box=136,1863,308,1997 size=700x545 on=G04
2026-12-02 09:11:21 UTC  CROP  X01 X01_c01.jpg scan_box=1037,571,1525,688 size=700x168 on=G02
2026-12-02 09:13:43 UTC  READINGS  places=20 letters=39 seen_sha256=7d715452d6a322f520c59af5178455e3bb10124ed10dcc0285a11f7768d27535
2026-12-02 09:15:38 UTC  CROP  P04 P04_c02.jpg scan_box=819,281,979,336 size=700x241
2026-12-02 09:15:38 UTC  CROP  P17 P17_c02.jpg scan_box=331,1420,993,1520 size=700x106
2026-12-02 09:15:38 UTC  CROP  X02 X02_c01.jpg scan_box=1042,279,1237,355 size=700x273 on=G01
2026-12-02 09:18:17 UTC  APPLY  places=20 changed=10 page_sha256=4fe0faca6bebbeb7a678160e457d4b6cab7e0a403adfc56781c3745ec6b152aa answers_sha256=cc996bc919f7c21479a8c0989d6b55005f00c928f147c1e1e1e6cf009c61f2a7 unknown_commands=0
2026-12-02 09:18:17 UTC  DONE  all conditions hold
2026-12-02 09:24:35 UTC  DONE  all conditions hold
```
