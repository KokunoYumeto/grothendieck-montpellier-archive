# How the run worked: Q60_05_60_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_05_60_025

Page: cote 60, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:18 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-02 12:57:57 UTC  CROP  P01 P01_c01.jpg scan_box=196,97,820,177 size=700x90
2026-12-02 12:57:58 UTC  CROP  P02 P02_c01.jpg scan_box=1041,100,1143,177 size=700x528
2026-12-02 12:57:58 UTC  CROP  P03 P03_c01.jpg scan_box=188,238,693,340 size=700x141
2026-12-02 12:57:58 UTC  CROP  P04 P04_c01.jpg scan_box=542,323,886,439 size=700x236
2026-12-02 12:57:58 UTC  CROP  P04 P04_c02.jpg scan_box=163,472,641,581 size=700x160
2026-12-02 12:57:58 UTC  CROP  P05 P05_c01.jpg scan_box=378,687,899,814 size=700x171
2026-12-02 12:57:59 UTC  CROP  P06 P06_c01.jpg scan_box=402,807,953,921 size=700x145 on=G02
2026-12-02 12:57:59 UTC  CROP  P07 P07_c01.jpg scan_box=534,913,1004,1069 size=700x232
2026-12-02 12:57:59 UTC  CROP  P08 P08_c01.jpg scan_box=171,1094,436,1211 size=700x309
2026-12-02 12:58:00 UTC  CROP  P08 P08_c02.jpg scan_box=509,1088,1000,1204 size=700x165
2026-12-02 12:58:00 UTC  CROP  P09 P09_c01.jpg scan_box=183,1278,719,1401 size=700x161 on=G03
2026-12-02 12:58:00 UTC  CROP  P10 P10_c01.jpg scan_box=789,1353,1214,1449 size=700x158
2026-12-02 12:58:00 UTC  CROP  P12 P12_c01.jpg scan_box=1347,1411,1658,1582 size=700x385 on=page.jpg
2026-12-02 12:58:01 UTC  CROP  P13 P13_c01.jpg scan_box=1421,1505,1619,1610 size=700x371
2026-12-02 12:58:01 UTC  CROP  P15 P15_c01.jpg scan_box=845,1689,1099,1810 size=700x333
2026-12-02 12:58:01 UTC  CROP  P15 P15_c02.jpg scan_box=157,1714,549,1837 size=700x220
2026-12-02 12:58:01 UTC  CROP  P16 P16_c01.jpg scan_box=1302,1716,1528,1775 size=700x183
2026-12-02 12:58:02 UTC  CROP  P18 P18_c01.jpg scan_box=422,2000,601,2104 size=700x407
2026-12-02 12:58:02 UTC  CROP  P18 P18_c02.jpg scan_box=764,1966,968,2052 size=700x295
2026-12-02 12:58:02 UTC  CROP  P19 P19_c01.jpg scan_box=1224,1097,1605,1245 size=700x272 on=G02
2026-12-02 12:58:02 UTC  CROP  P20 P20_c01.jpg scan_box=977,625,1268,732 size=700x257 on=G01
2026-12-02 12:58:54 UTC  CROP  P02 P02_c02.jpg scan_box=1240,87,1400,190 size=700x451 on=page.jpg
2026-12-02 12:58:54 UTC  CROP  P09 P09_c02.jpg scan_box=180,1382,372,1518 size=700x496 on=G03
2026-12-02 12:59:32 UTC  READINGS  places=17 letters=34 seen_sha256=7a9edb189dda484f7873c021ea2df56ae2df75259db4dac3c82c848f2c5a5383
2026-12-02 13:01:52 UTC  CROP  P07 P07_c02.jpg scan_box=290,916,405,1039 size=654x700
2026-12-02 13:01:53 UTC  CROP  P18 P18_c03.jpg scan_box=587,1985,776,2097 size=700x415
2026-12-02 13:01:53 UTC  CROP  P14 P14_c01.jpg scan_box=442,1562,950,1678 size=700x160 on=G04
2026-12-02 13:02:42 UTC  CROP  X01 X01_c01.jpg scan_box=146,1949,215,2020 size=680x700 on=G04
2026-12-02 13:04:34 UTC  APPLY  places=17 changed=11 page_sha256=864405f241e6224e349283c88aec9f3f19ae736baaa891a902fe6e087f5ac803 answers_sha256=60b499a2fa811005bb47ccdf5b31a1f25250d55fb28abb67b98bd110c5aa9c25 unknown_commands=0
2026-12-02 13:04:34 UTC  DONE  all conditions hold
2026-12-02 13:16:19 UTC  APPLY  places=17 changed=11 page_sha256=864405f241e6224e349283c88aec9f3f19ae736baaa891a902fe6e087f5ac803 answers_sha256=12217c91af1620db25ccd1ea43146321631c8638812dba70bb350ef37f1e4991 unknown_commands=0
2026-12-02 13:16:19 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
