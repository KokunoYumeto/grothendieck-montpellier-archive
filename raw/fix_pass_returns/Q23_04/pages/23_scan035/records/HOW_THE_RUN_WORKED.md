# How the run worked: Q23_04_23_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_04_23_035

Page: cote 23, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:20 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=33
2026-12-02 09:12:22 UTC  CROP  P01 P01_c01.jpg scan_box=99,26,477,119 size=700x172
2026-12-02 09:12:22 UTC  CROP  P01 P01_c02.jpg scan_box=214,209,552,311 size=700x211
2026-12-02 09:12:23 UTC  CROP  P02 P02_c01.jpg scan_box=622,133,798,200 size=700x266
2026-12-02 09:12:23 UTC  CROP  P03 P03_c01.jpg scan_box=1357,88,1713,257 size=700x332
2026-12-02 09:12:23 UTC  CROP  P04 P04_c01.jpg scan_box=1439,154,1525,218 size=700x521
2026-12-02 09:12:23 UTC  CROP  P06 P06_c01.jpg scan_box=1416,225,1649,292 size=700x201
2026-12-02 09:12:23 UTC  CROP  P08 P08_c01.jpg scan_box=782,279,1357,368 size=700x108
2026-12-02 09:12:23 UTC  CROP  P09 P09_c01.jpg scan_box=91,378,463,475 size=700x183
2026-12-02 09:12:23 UTC  CROP  P09 P09_c02.jpg scan_box=538,414,638,499 size=700x595
2026-12-02 09:12:24 UTC  CROP  P10 P10_c01.jpg scan_box=1458,479,1669,558 size=700x262
2026-12-02 09:12:24 UTC  CROP  P13 P13_c01.jpg scan_box=799,946,1240,1028 size=700x130
2026-12-02 09:12:24 UTC  CROP  P14 P14_c01.jpg scan_box=1344,958,1556,1032 size=700x244
2026-12-02 09:12:24 UTC  CROP  P16 P16_c01.jpg scan_box=316,1113,623,1204 size=700x207
2026-12-02 09:12:24 UTC  CROP  P17 P17_c01.jpg scan_box=793,1122,880,1195 size=700x587
2026-12-02 09:12:24 UTC  CROP  P18 P18_c01.jpg scan_box=673,1316,787,1385 size=700x424
2026-12-02 09:12:25 UTC  CROP  P19 P19_c01.jpg scan_box=888,1304,1093,1372 size=700x232
2026-12-02 09:12:25 UTC  CROP  P20 P20_c01.jpg scan_box=176,1559,896,1633 size=700x72
2026-12-02 09:12:25 UTC  CROP  P21 P21_c01.jpg scan_box=222,1720,379,1802 size=700x366
2026-12-02 09:12:25 UTC  CROP  P21 P21_c02.jpg scan_box=587,1719,756,1796 size=700x319
2026-12-02 09:12:25 UTC  CROP  P23 P23_c01.jpg scan_box=534,1810,806,1885 size=700x193
2026-12-02 09:12:25 UTC  CROP  P24 P24_c01.jpg scan_box=867,1898,1126,1968 size=700x189
2026-12-02 09:12:25 UTC  CROP  P25 P25_c01.jpg scan_box=1483,1912,1661,1973 size=700x240
2026-12-02 09:12:26 UTC  CROP  P26 P26_c01.jpg scan_box=209,1990,552,2092 size=700x208
2026-12-02 09:12:26 UTC  CROP  P27 P27_c01.jpg scan_box=901,2013,975,2075 size=700x586
2026-12-02 09:12:26 UTC  CROP  P28 P28_c01.jpg scan_box=1479,1987,1708,2091 size=700x318
2026-12-02 09:12:26 UTC  CROP  P29 P29_c01.jpg scan_box=207,2096,357,2182 size=700x401
2026-12-02 09:12:26 UTC  CROP  P31 P31_c01.jpg scan_box=818,2109,908,2167 size=700x451
2026-12-02 09:12:26 UTC  CROP  P32 P32_c01.jpg scan_box=1048,2108,1241,2174 size=700x239
2026-12-02 09:12:27 UTC  CROP  P33 P33_c01.jpg scan_box=1409,2098,1557,2164 size=700x312
2026-12-02 09:12:27 UTC  CROP  P34 P34_c01.jpg scan_box=618,28,979,137 size=700x211 on=G01
2026-12-02 09:12:27 UTC  CROP  P35 P35_c01.jpg scan_box=1146,14,1365,80 size=700x211 on=G01
2026-12-02 09:13:52 UTC  READINGS  places=28 letters=55 seen_sha256=068469df3d74e08477075f4f5bd9a6c267d76f8baf1b91618bc19de058097643
2026-12-02 09:15:27 UTC  CROP  P20 P20_c02.jpg scan_box=1144,1646,1321,1717 size=700x281 on=G05
2026-12-02 09:15:27 UTC  CROP  X01 X01_c01.jpg scan_box=928,1402,1019,1471 size=700x531 on=G04
2026-12-02 09:15:27 UTC  CROP  P07 P07_c01.jpg scan_box=938,278,1074,354 size=700x391 on=G01
2026-12-02 09:15:27 UTC  CROP  P15 P15_c01.jpg scan_box=1076,1036,1202,1117 size=700x450 on=G03
2026-12-02 09:17:31 UTC  APPLY  places=28 changed=7 page_sha256=e98ffd3256477a2c0d8c5d2adfaa499f42ea8a11e16fffa35cf3dea069bc59dc answers_sha256=1f5018e8a7c4e340666027298139e53ee1bbed93a7f3365bed2c9f98fc09273d unknown_commands=0
2026-12-02 09:17:31 UTC  DONE  all conditions hold
2026-12-02 09:43:53 UTC  DONE  all conditions hold
2026-12-02 09:47:14 UTC  DONE  all conditions hold
```
