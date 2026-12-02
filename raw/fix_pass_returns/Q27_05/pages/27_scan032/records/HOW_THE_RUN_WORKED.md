# How the run worked: Q27_05_27_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_05_27_032

Page: cote 27, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:12 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-02 12:56:26 UTC  CROP  P03 P03_c01.jpg scan_box=296,263,657,375 size=700x217
2026-12-02 12:56:26 UTC  CROP  P04 P04_c01.jpg scan_box=666,261,961,395 size=700x318
2026-12-02 12:56:26 UTC  CROP  P05 P05_c01.jpg scan_box=751,334,1084,402 size=700x143
2026-12-02 12:56:27 UTC  CROP  P06 P06_c01.jpg scan_box=1204,396,1666,501 size=700x159
2026-12-02 12:56:27 UTC  CROP  P07 P07_c01.jpg scan_box=412,521,1007,607 size=700x101
2026-12-02 12:56:27 UTC  CROP  P09 P09_c01.jpg scan_box=230,922,471,1022 size=700x290
2026-12-02 12:56:27 UTC  CROP  P10 P10_c01.jpg scan_box=492,922,654,999 size=700x333
2026-12-02 12:56:27 UTC  CROP  P13 P13_c01.jpg scan_box=391,1161,907,1300 size=700x189
2026-12-02 12:56:28 UTC  CROP  P13 P13_c02.jpg scan_box=1292,1208,1557,1300 size=700x243
2026-12-02 12:56:28 UTC  CROP  P13 P13_c03.jpg scan_box=722,1321,1168,1448 size=700x199
2026-12-02 12:56:28 UTC  CROP  P14 P14_c01.jpg scan_box=248,1440,524,1548 size=700x274
2026-12-02 12:56:28 UTC  CROP  P15 P15_c01.jpg scan_box=392,1538,508,1611 size=700x441
2026-12-02 12:56:28 UTC  CROP  P18 P18_c01.jpg scan_box=1163,1801,1425,1879 size=700x208
2026-12-02 12:56:29 UTC  CROP  P19 P19_c01.jpg scan_box=711,1909,834,1979 size=700x398
2026-12-02 12:56:29 UTC  CROP  P20 P20_c01.jpg scan_box=1023,1902,1234,1986 size=700x279
2026-12-02 12:56:29 UTC  CROP  P21 P21_c01.jpg scan_box=902,1982,1018,2085 size=700x622
2026-12-02 12:56:29 UTC  CROP  P22 P22_c01.jpg scan_box=1096,2006,1428,2110 size=700x219
2026-12-02 12:56:30 UTC  CROP  P23 P23_c01.jpg scan_box=1047,2093,1440,2152 size=700x105
2026-12-02 12:58:54 UTC  READINGS  places=17 letters=31 seen_sha256=af426bb81648c75819fa6898636b6f6b59e341c8ab8f91c10e994f4c4ad695b7
2026-12-02 13:03:21 UTC  CROP  P07 P07_c02.jpg scan_box=1029,514,1132,587 size=700x496
2026-12-02 13:03:21 UTC  CROP  X01 X01_c01.jpg scan_box=498,1027,697,1109 size=700x288 on=G02
2026-12-02 13:03:22 UTC  CROP  X02 X02_c01.jpg scan_box=1173,1014,1451,1135 size=700x305 on=G02
2026-12-02 13:06:35 UTC  APPLY  places=17 changed=12 page_sha256=b21c22b08d8bd4e86275cb5f2d259325bd4b55903024318b51776ab823aac848 answers_sha256=dd4467e7d9fd240701c59f587f86154b1056807cd1b425da2d6158875514024d unknown_commands=0
2026-12-02 13:06:35 UTC  DONE  all conditions hold
2026-12-02 13:09:00 UTC  DONE  all conditions hold
```
