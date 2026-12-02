# How the run worked: Q114_01_114_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q114_01_114_005

Page: cote 114, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:36 UTC  PLACES  places=30 pictures=7 his=0 placed_by_map=39
2026-12-02 09:24:35 UTC  CROP  P02 P02_c01.jpg scan_box=218,292,513,489 size=700x467
2026-12-02 09:24:35 UTC  CROP  P03 P03_c01.jpg scan_box=278,385,507,483 size=700x300
2026-12-02 09:24:36 UTC  CROP  P04 P04_c01.jpg scan_box=638,291,1242,399 size=700x125
2026-12-02 09:24:36 UTC  CROP  P07 P07_c01.jpg scan_box=1218,626,1638,715 size=700x148
2026-12-02 09:24:36 UTC  CROP  P09 P09_c01.jpg scan_box=1379,675,1609,754 size=700x240
2026-12-02 09:24:36 UTC  CROP  P10 P10_c01.jpg scan_box=273,750,609,819 size=700x144
2026-12-02 09:24:36 UTC  CROP  P12 P12_c01.jpg scan_box=1328,705,1654,826 size=700x260
2026-12-02 09:24:36 UTC  CROP  P13 P13_c01.jpg scan_box=1128,820,1520,925 size=700x188
2026-12-02 09:24:37 UTC  CROP  P13 P13_c02.jpg scan_box=421,806,1129,947 size=700x139
2026-12-02 09:24:37 UTC  CROP  P14 P14_c01.jpg scan_box=546,941,750,1028 size=700x299
2026-12-02 09:24:37 UTC  CROP  P14 P14_c02.jpg scan_box=985,925,1485,1046 size=700x169
2026-12-02 09:24:37 UTC  CROP  P15 P15_c01.jpg scan_box=258,1055,687,1161 size=700x173
2026-12-02 09:24:37 UTC  CROP  P16 P16_c01.jpg scan_box=471,1147,682,1232 size=700x282
2026-12-02 09:24:37 UTC  CROP  P17 P17_c01.jpg scan_box=320,1193,695,1291 size=700x183
2026-12-02 09:24:37 UTC  CROP  P18 P18_c01.jpg scan_box=379,1287,744,1424 size=700x263
2026-12-02 09:24:38 UTC  CROP  P19 P19_c01.jpg scan_box=470,1285,552,1363 size=700x666
2026-12-02 09:24:38 UTC  CROP  P20 P20_c01.jpg scan_box=1012,1097,1365,1212 size=700x228
2026-12-02 09:24:38 UTC  CROP  P20 P20_c02.jpg scan_box=1362,1108,1660,1235 size=700x298
2026-12-02 09:24:38 UTC  CROP  P21 P21_c01.jpg scan_box=1337,1192,1604,1386 size=700x509 on=G03
2026-12-02 09:24:38 UTC  CROP  P22 P22_c01.jpg scan_box=1170,1435,1660,1546 size=700x159
2026-12-02 09:24:38 UTC  CROP  P23 P23_c01.jpg scan_box=216,1542,1082,1675 size=700x108
2026-12-02 09:24:39 UTC  CROP  P25 P25_c01.jpg scan_box=1229,1522,1647,1727 size=700x343
2026-12-02 09:24:39 UTC  CROP  P27 P27_c01.jpg scan_box=1117,1725,1262,1798 size=700x352
2026-12-02 09:24:39 UTC  CROP  P28 P28_c01.jpg scan_box=1315,1697,1574,1832 size=700x365
2026-12-02 09:24:40 UTC  CROP  P30 P30_c01.jpg scan_box=566,1826,914,1948 size=700x245
2026-12-02 09:24:40 UTC  CROP  P32 P32_c01.jpg scan_box=991,1908,1200,2039 size=700x439
2026-12-02 09:24:40 UTC  CROP  P35 P35_c01.jpg scan_box=327,2127,771,2218 size=700x143
2026-12-02 09:24:41 UTC  CROP  P37 P37_c01.jpg scan_box=317,2206,622,2286 size=700x184
2026-12-02 09:24:41 UTC  CROP  P38 P38_c01.jpg scan_box=971,2179,1252,2266 size=700x217
2026-12-02 09:24:41 UTC  CROP  P38 P38_c02.jpg scan_box=1285,2188,1659,2311 size=700x230
2026-12-02 09:24:41 UTC  CROP  P39 P39_c01.jpg scan_box=333,2292,785,2405 size=700x175
2026-12-02 09:24:41 UTC  CROP  P39 P39_c02.jpg scan_box=788,2304,1047,2404 size=700x270
2026-12-02 09:24:41 UTC  CROP  P40 P40_c01.jpg scan_box=28,726,320,824 size=700x235
2026-12-02 09:24:42 UTC  CROP  P41 P41_c01.jpg scan_box=14,814,234,1116 size=510x700
2026-12-02 09:24:42 UTC  CROP  P42 P42_c01.jpg scan_box=16,1204,244,1489 size=560x700 on=G03
2026-12-02 09:28:12 UTC  READINGS  places=30 letters=57 seen_sha256=3f8e8d3d2edf79e003d601ea7493c7e6deea2417b3928840eeca999e01f0e888
2026-12-02 09:29:30 UTC  CROP  P15 P15_c02.jpg scan_box=705,995,1036,1099 size=700x220 on=G03
2026-12-02 09:37:56 UTC  APPLY  places=30 changed=18 page_sha256=02dcfb6b949e69c66a77faeb29ba34746d03024290cb1b822ea95c28a8591d4e answers_sha256=e55c6a0ac45fc46c5e128a111b1da5f31dfbc7e450aced34cd3ae0bb2dab47df unknown_commands=0
2026-12-02 09:37:56 UTC  DONE  all conditions hold
2026-12-02 09:52:51 UTC  DONE  all conditions hold
```
