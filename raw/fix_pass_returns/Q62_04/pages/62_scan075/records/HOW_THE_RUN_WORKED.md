# How the run worked: Q62_04_62_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_04_62_075

Page: cote 62, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: X03 (none (G05 x0.87)).

## The log

```
2026-12-02 13:04:34 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=26
2026-12-02 13:07:40 UTC  CROP  P01 P01_c01.jpg scan_box=1217,138,1400,206 size=700x260
2026-12-02 13:07:41 UTC  CROP  P02 P02_c01.jpg scan_box=196,173,494,269 size=700x226
2026-12-02 13:07:41 UTC  CROP  P05 P05_c01.jpg scan_box=1508,397,1660,469 size=700x332
2026-12-02 13:07:41 UTC  CROP  P06 P06_c01.jpg scan_box=725,431,1079,522 size=700x180
2026-12-02 13:07:41 UTC  CROP  P08 P08_c01.jpg scan_box=303,595,485,662 size=700x258
2026-12-02 13:07:42 UTC  CROP  P09 P09_c01.jpg scan_box=620,587,813,670 size=700x301
2026-12-02 13:07:42 UTC  CROP  P10 P10_c01.jpg scan_box=725,820,1110,906 size=700x156
2026-12-02 13:07:42 UTC  CROP  P11 P11_c01.jpg scan_box=320,1070,572,1145 size=700x208
2026-12-02 13:07:42 UTC  CROP  P12 P12_c01.jpg scan_box=327,1208,580,1298 size=700x249
2026-12-02 13:07:43 UTC  CROP  P13 P13_c01.jpg scan_box=648,1205,908,1295 size=700x242
2026-12-02 13:07:43 UTC  CROP  P14 P14_c01.jpg scan_box=1461,1225,1566,1294 size=700x460
2026-12-02 13:07:43 UTC  CROP  P15 P15_c01.jpg scan_box=322,1309,479,1373 size=700x285
2026-12-02 13:07:43 UTC  CROP  P16 P16_c01.jpg scan_box=1472,1296,1624,1357 size=700x281
2026-12-02 13:07:43 UTC  CROP  P17 P17_c01.jpg scan_box=719,1336,826,1390 size=700x353
2026-12-02 13:07:44 UTC  CROP  P18 P18_c01.jpg scan_box=919,1362,1058,1423 size=700x307
2026-12-02 13:07:44 UTC  CROP  P20 P20_c01.jpg scan_box=426,1560,892,1648 size=700x132
2026-12-02 13:07:44 UTC  CROP  P22 P22_c01.jpg scan_box=1146,1684,1658,1767 size=700x113
2026-12-02 13:07:44 UTC  CROP  P23 P23_c01.jpg scan_box=594,1768,716,1891 size=694x700
2026-12-02 13:07:44 UTC  CROP  P23 P23_c02.jpg scan_box=757,1805,979,1886 size=700x255
2026-12-02 13:07:45 UTC  CROP  P23 P23_c03.jpg scan_box=1071,1791,1328,1873 size=700x223
2026-12-02 13:07:45 UTC  CROP  P24 P24_c01.jpg scan_box=1172,1911,1286,1977 size=700x405
2026-12-02 13:07:45 UTC  CROP  P25 P25_c01.jpg scan_box=366,1973,574,2035 size=700x209
2026-12-02 13:07:45 UTC  CROP  P26 P26_c01.jpg scan_box=834,2005,1003,2100 size=700x393
2026-12-02 13:07:45 UTC  CROP  P26 P26_c02.jpg scan_box=993,2050,1267,2119 size=700x176
2026-12-02 13:07:46 UTC  CROP  P26 P26_c03.jpg scan_box=1425,2050,1664,2120 size=700x205
2026-12-02 13:07:46 UTC  CROP  P27 P27_c01.jpg scan_box=1061,1593,1678,1730 size=700x155 on=G05
2026-12-02 13:10:52 UTC  READINGS  places=23 letters=44 seen_sha256=991e01ed3ea6e48cb35aaecc15ab0cf3622abca1aecb3786b9b95a99cffb25b1
2026-12-02 13:12:36 UTC  CROP  P27 P27_c02.jpg scan_box=1342,1649,1679,1734 size=700x177 on=G05
2026-12-02 13:19:42 UTC  CROP  X02 X02_c01.jpg scan_box=747,196,1177,286 size=700x147 on=G01
2026-12-02 13:21:34 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 13:21:48 UTC  APPLY  places=23 changed=13 page_sha256=a0edd0ab2a6d0d53623c6f4e35ff5c0ca6e2f1a87bcdb0d56686a9c842f6844a answers_sha256=af6ff99ace531fe24382439eb418e8faa0303acd10903a7e82fb53d893f62d51 unknown_commands=0
2026-12-02 13:21:49 UTC  DONE  all conditions hold
2026-12-02 13:26:54 UTC  DONE  all conditions hold
```
