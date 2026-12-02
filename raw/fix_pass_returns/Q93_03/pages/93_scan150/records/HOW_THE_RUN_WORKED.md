# How the run worked: Q93_03_93_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_03_93_150

Page: cote 93, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:27 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=40
2026-12-02 12:37:46 UTC  CROP  P01 P01_c01.jpg scan_box=688,55,772,119 size=700x533
2026-12-02 12:37:46 UTC  CROP  P03 P03_c01.jpg scan_box=917,54,1013,122 size=700x496
2026-12-02 12:37:46 UTC  CROP  P05 P05_c01.jpg scan_box=1143,98,1335,184 size=700x314
2026-12-02 12:37:46 UTC  CROP  P08 P08_c01.jpg scan_box=1074,176,1167,249 size=700x549
2026-12-02 12:37:47 UTC  CROP  P10 P10_c01.jpg scan_box=48,117,201,321 size=525x700 on=G01
2026-12-02 12:37:47 UTC  CROP  P13 P13_c01.jpg scan_box=1342,531,1625,603 size=700x178
2026-12-02 12:37:47 UTC  CROP  P15 P15_c01.jpg scan_box=585,692,902,778 size=700x190
2026-12-02 12:37:47 UTC  CROP  P16 P16_c01.jpg scan_box=398,791,577,869 size=700x305
2026-12-02 12:37:48 UTC  CROP  P17 P17_c01.jpg scan_box=678,779,881,843 size=700x221
2026-12-02 12:37:48 UTC  CROP  P18 P18_c01.jpg scan_box=693,832,848,929 size=700x438
2026-12-02 12:37:48 UTC  CROP  P18 P18_c02.jpg scan_box=1200,829,1467,931 size=700x267
2026-12-02 12:37:48 UTC  CROP  P19 P19_c01.jpg scan_box=1475,941,1629,1027 size=700x391
2026-12-02 12:37:49 UTC  CROP  P20 P20_c01.jpg scan_box=596,1022,856,1119 size=700x261
2026-12-02 12:37:49 UTC  CROP  P21 P21_c01.jpg scan_box=1315,977,1387,1069 size=548x700
2026-12-02 12:37:49 UTC  CROP  P21 P21_c02.jpg scan_box=1492,989,1672,1080 size=700x354
2026-12-02 12:37:49 UTC  CROP  P22 P22_c01.jpg scan_box=246,1132,660,1227 size=700x161
2026-12-02 12:37:50 UTC  CROP  P26 P26_c01.jpg scan_box=817,1277,945,1355 size=700x427
2026-12-02 12:37:50 UTC  CROP  P27 P27_c01.jpg scan_box=906,1365,1166,1458 size=700x250
2026-12-02 12:37:50 UTC  CROP  P29 P29_c01.jpg scan_box=672,1423,838,1486 size=700x266
2026-12-02 12:37:50 UTC  CROP  P30 P30_c01.jpg scan_box=858,1459,948,1523 size=700x498
2026-12-02 12:37:51 UTC  CROP  P31 P31_c01.jpg scan_box=255,1588,354,1660 size=700x509
2026-12-02 12:37:51 UTC  CROP  P35 P35_c01.jpg scan_box=1168,1613,1270,1674 size=700x419 on=G05
2026-12-02 12:37:51 UTC  CROP  P36 P36_c01.jpg scan_box=655,1713,728,1806 size=549x700
2026-12-02 12:37:51 UTC  CROP  P37 P37_c01.jpg scan_box=1179,1770,1327,1840 size=700x331
2026-12-02 12:37:52 UTC  CROP  P37 P37_c02.jpg scan_box=1332,1809,1503,1875 size=700x270
2026-12-02 12:37:52 UTC  CROP  P38 P38_c01.jpg scan_box=1025,1906,1096,1980 size=672x700
2026-12-02 12:37:52 UTC  CROP  P39 P39_c01.jpg scan_box=1141,1892,1398,1968 size=700x207
2026-12-02 12:37:52 UTC  CROP  P41 P41_c01.jpg scan_box=51,116,198,199 size=700x395 on=G01
2026-12-02 12:39:37 UTC  READINGS  places=27 letters=54 seen_sha256=23a2c23333a6837ff99a4a093c7d9c8836659bc080666bf6845569350dd81502
2026-12-02 12:41:17 UTC  CROP  P15 P15_c02.jpg scan_box=727,697,895,765 size=700x283
2026-12-02 12:41:17 UTC  CROP  P37 P37_c03.jpg scan_box=949,1818,1177,1898 size=700x246
2026-12-02 12:41:17 UTC  CROP  X01 X01_c01.jpg scan_box=616,775,686,848 size=671x700 on=G02
2026-12-02 12:41:18 UTC  CROP  P32 P32_c01.jpg scan_box=591,1553,826,1652 size=700x295 on=G04
2026-12-02 12:45:11 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:45:43 UTC  APPLY  places=27 changed=10 page_sha256=046cc6bceae2335cca329e75b2645804097bc8c722f2ac0c1367934b0d0a4aa1 answers_sha256=43ff99fb64dc449bd4033ee3359ca616db2eb5a95f83f337208114abed930036 unknown_commands=0
2026-12-02 12:45:43 UTC  DONE  all conditions hold
2026-12-02 12:57:55 UTC  DONE  all conditions hold
```
