# How the run worked: Q91_13_91_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_13_91_093

Page: cote 91, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 3 |
| kept, on a close-up | 15 |

Changed without a close-up: P27 (none (G06 x1.00)), P28 (none (G06 x1.00)), P32 (none (G06 x1.00)).

## The log

```
2026-12-02 09:14:29 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=40
2026-12-02 09:16:05 UTC  CROP  P03 P03_c01.jpg scan_box=1347,66,1491,137 size=700x345
2026-12-02 09:16:06 UTC  CROP  P06 P06_c01.jpg scan_box=883,126,1295,206 size=700x136
2026-12-02 09:16:06 UTC  CROP  P07 P07_c01.jpg scan_box=534,445,780,527 size=700x233
2026-12-02 09:16:06 UTC  CROP  P09 P09_c01.jpg scan_box=370,613,774,686 size=700x126
2026-12-02 09:16:06 UTC  CROP  P11 P11_c01.jpg scan_box=491,682,836,766 size=700x170
2026-12-02 09:16:06 UTC  CROP  P12 P12_c01.jpg scan_box=858,673,978,749 size=700x443
2026-12-02 09:16:06 UTC  CROP  P15 P15_c01.jpg scan_box=1213,721,1607,826 size=700x187
2026-12-02 09:16:07 UTC  CROP  P17 P17_c01.jpg scan_box=742,887,1054,950 size=700x141
2026-12-02 09:16:07 UTC  CROP  P18 P18_c01.jpg scan_box=361,979,504,1038 size=700x289
2026-12-02 09:16:07 UTC  CROP  P19 P19_c01.jpg scan_box=631,943,902,1038 size=700x245
2026-12-02 09:16:07 UTC  CROP  P20 P20_c01.jpg scan_box=1469,940,1620,1018 size=700x362
2026-12-02 09:16:07 UTC  CROP  P22 P22_c01.jpg scan_box=1238,1032,1424,1104 size=700x271
2026-12-02 09:16:07 UTC  CROP  P23 P23_c01.jpg scan_box=337,1138,691,1202 size=700x127
2026-12-02 09:16:07 UTC  CROP  P25 P25_c01.jpg scan_box=355,1213,690,1281 size=700x142
2026-12-02 09:16:08 UTC  CROP  P26 P26_c01.jpg scan_box=888,1201,1029,1268 size=700x333
2026-12-02 09:16:08 UTC  CROP  P29 P29_c01.jpg scan_box=698,1335,805,1402 size=700x438
2026-12-02 09:16:08 UTC  CROP  P30 P30_c01.jpg scan_box=1484,1330,1649,1405 size=700x318
2026-12-02 09:16:08 UTC  CROP  P31 P31_c01.jpg scan_box=495,1420,634,1490 size=700x353
2026-12-02 09:16:08 UTC  CROP  P35 P35_c01.jpg scan_box=1300,1588,1635,1671 size=700x173
2026-12-02 09:16:08 UTC  CROP  P36 P36_c01.jpg scan_box=669,1679,961,1774 size=700x228
2026-12-02 09:16:09 UTC  CROP  P37 P37_c01.jpg scan_box=838,1816,1188,1910 size=700x188
2026-12-02 09:16:09 UTC  CROP  P38 P38_c01.jpg scan_box=377,1921,519,2023 size=700x503
2026-12-02 09:16:09 UTC  CROP  P39 P39_c01.jpg scan_box=573,1879,1019,1991 size=700x176
2026-12-02 09:16:09 UTC  CROP  P40 P40_c01.jpg scan_box=1018,1959,1657,2053 size=700x103
2026-12-02 09:16:09 UTC  CROP  P41 P41_c01.jpg scan_box=34,441,242,608 size=700x562 on=G02
2026-12-02 09:16:09 UTC  CROP  P42 P42_c01.jpg scan_box=49,1764,498,2141 size=700x588 on=G07
2026-12-02 09:18:04 UTC  READINGS  places=26 letters=52 seen_sha256=1cf16a236687abb402c8a2b75a0d8f91ce17e3fdf1a252ce0cf6c0ce95248f2d
2026-12-02 09:19:11 UTC  CROP  P42 P42_c02.jpg scan_box=120,1967,421,2131 size=700x381 on=G07
2026-12-02 09:19:11 UTC  CROP  X01 X01_c01.jpg scan_box=1360,732,1559,790 size=700x204 on=G03
2026-12-02 09:20:51 UTC  CROP  X02 X02_c01.jpg scan_box=1008,136,1287,200 size=700x161 on=G01
2026-12-02 09:20:51 UTC  CROP  X06 X06_c01.jpg scan_box=429,1961,702,2055 size=700x241 on=G07
2026-12-02 09:22:29 UTC  APPLY  places=26 changed=17 page_sha256=b2ffe0262a9c3036ab1593eaa11fc23da469a97b0fedc66da6ee962a0663771a answers_sha256=8667e7dfdcc1212c3ebc8c184555ad89ad8867f02f873caaaf1ca1329eb7f256 unknown_commands=0
2026-12-02 09:22:29 UTC  DONE  all conditions hold
2026-12-02 09:40:28 UTC  DONE  all conditions hold
```
