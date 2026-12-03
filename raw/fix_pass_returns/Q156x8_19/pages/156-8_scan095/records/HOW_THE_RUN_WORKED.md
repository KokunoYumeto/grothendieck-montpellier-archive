# How the run worked: Q156x8_19_156-8_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_19_156-8_095

Page: cote 156-8, scan 95. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:11 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=24
2026-12-03 14:08:08 UTC  CROP  P01 P01_c01.jpg scan_box=1029,83,1247,166 size=700x267
2026-12-03 14:08:08 UTC  CROP  P02 P02_c01.jpg scan_box=311,299,610,356 size=700x133
2026-12-03 14:08:09 UTC  CROP  P03 P03_c01.jpg scan_box=953,252,1191,319 size=700x197
2026-12-03 14:08:09 UTC  CROP  P05 P05_c01.jpg scan_box=716,333,1107,412 size=700x141
2026-12-03 14:08:09 UTC  CROP  P06 P06_c01.jpg scan_box=850,431,1256,533 size=700x176
2026-12-03 14:08:09 UTC  CROP  P07 P07_c01.jpg scan_box=611,684,818,765 size=700x274
2026-12-03 14:08:09 UTC  CROP  P09 P09_c01.jpg scan_box=969,780,1159,885 size=700x387
2026-12-03 14:08:09 UTC  CROP  P10 P10_c01.jpg scan_box=958,887,1325,953 size=700x126
2026-12-03 14:08:10 UTC  CROP  P11 P11_c01.jpg scan_box=1090,1065,1428,1127 size=700x128
2026-12-03 14:08:10 UTC  CROP  P12 P12_c01.jpg scan_box=652,1176,948,1247 size=700x168
2026-12-03 14:08:10 UTC  CROP  P13 P13_c01.jpg scan_box=285,1271,538,1347 size=700x210
2026-12-03 14:08:10 UTC  CROP  P15 P15_c01.jpg scan_box=1155,1196,1357,1278 size=700x284
2026-12-03 14:08:10 UTC  CROP  P17 P17_c01.jpg scan_box=1203,1280,1415,1368 size=700x291
2026-12-03 14:08:11 UTC  CROP  P18 P18_c01.jpg scan_box=614,1371,940,1431 size=700x129
2026-12-03 14:08:11 UTC  CROP  P19 P19_c01.jpg scan_box=237,1469,416,1557 size=700x344
2026-12-03 14:08:11 UTC  CROP  P23 P23_c01.jpg scan_box=866,1675,1211,1763 size=700x179
2026-12-03 14:08:11 UTC  CROP  P23 P23_c02.jpg scan_box=985,1750,1640,1850 size=700x107
2026-12-03 14:08:11 UTC  CROP  P24 P24_c01.jpg scan_box=1296,1930,1562,2010 size=700x211
2026-12-03 14:08:11 UTC  CROP  P24 P24_c02.jpg scan_box=1291,2019,1472,2055 size=700x139
2026-12-03 14:09:02 UTC  CROP  P11 P11_c02.jpg scan_box=462,1012,1061,1103 size=700x106
2026-12-03 14:09:03 UTC  CROP  P15 P15_c02.jpg scan_box=601,1296,874,1394 size=700x251
2026-12-03 14:09:03 UTC  CROP  P23 P23_c03.jpg scan_box=1243,1629,1641,1690 size=700x107
2026-12-03 14:10:09 UTC  READINGS  places=18 letters=36 seen_sha256=0180ac7bc3fd5b25680f30c47f62e33744421bc35a54b17459af109bfc50c7dc
2026-12-03 14:11:00 UTC  CROP  P09 P09_c02.jpg scan_box=544,796,629,875 size=700x651
2026-12-03 14:13:04 UTC  APPLY  places=18 changed=7 page_sha256=488486d8a84bd747dae64ed165fccf82daacc724878ec3873f37e6e853af728d answers_sha256=45ff158a68c04b0ce1fdc78c86dbcd34f3fcc97583f20c8bf17fb43213ba917f unknown_commands=0
2026-12-03 14:13:04 UTC  DONE  all conditions hold
```
