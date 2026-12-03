# How the run worked: Q85_15_85_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_15_85_079

Page: cote 85, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:21:45 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 08:23:11 UTC  CROP  P02 P02_c01.jpg scan_box=322,291,814,386 size=700x135
2026-12-03 08:23:12 UTC  CROP  P03 P03_c01.jpg scan_box=1178,273,1650,392 size=700x176
2026-12-03 08:23:12 UTC  CROP  P04 P04_c01.jpg scan_box=1166,495,1377,549 size=700x179
2026-12-03 08:23:13 UTC  CROP  P06 P06_c01.jpg scan_box=594,671,676,710 size=700x333
2026-12-03 08:23:13 UTC  CROP  P08 P08_c01.jpg scan_box=1212,739,1580,827 size=700x167
2026-12-03 08:23:13 UTC  CROP  P09 P09_c01.jpg scan_box=788,850,1303,910 size=700x82
2026-12-03 08:23:14 UTC  CROP  P10 P10_c01.jpg scan_box=910,1007,1196,1066 size=700x144
2026-12-03 08:23:14 UTC  CROP  P11 P11_c01.jpg scan_box=356,1066,541,1146 size=700x303
2026-12-03 08:23:14 UTC  CROP  P12 P12_c01.jpg scan_box=1191,1050,1270,1120 size=700x620
2026-12-03 08:23:15 UTC  CROP  P13 P13_c01.jpg scan_box=239,1160,362,1238 size=700x444
2026-12-03 08:23:15 UTC  CROP  P13 P13_c02.jpg scan_box=385,1157,623,1242 size=700x250
2026-12-03 08:23:16 UTC  CROP  P13 P13_c03.jpg scan_box=652,1161,877,1241 size=700x249
2026-12-03 08:23:16 UTC  CROP  P14 P14_c01.jpg scan_box=998,1144,1175,1239 size=700x376
2026-12-03 08:23:16 UTC  CROP  P15 P15_c01.jpg scan_box=1256,1183,1459,1241 size=700x200
2026-12-03 08:23:17 UTC  CROP  P16 P16_c01.jpg scan_box=434,1287,507,1335 size=700x460
2026-12-03 08:23:17 UTC  CROP  P17 P17_c01.jpg scan_box=1067,1264,1210,1336 size=700x352
2026-12-03 08:23:18 UTC  CROP  P17 P17_c02.jpg scan_box=1213,1260,1458,1345 size=700x243
2026-12-03 08:23:18 UTC  CROP  P18 P18_c01.jpg scan_box=1241,1405,1552,1506 size=700x227
2026-12-03 08:23:18 UTC  CROP  P20 P20_c01.jpg scan_box=807,1643,1021,1707 size=700x209
2026-12-03 08:23:19 UTC  CROP  P21 P21_c01.jpg scan_box=348,1728,490,1803 size=700x370
2026-12-03 08:23:19 UTC  CROP  P22 P22_c01.jpg scan_box=577,1730,784,1804 size=700x250
2026-12-03 08:23:20 UTC  CROP  P23 P23_c01.jpg scan_box=1185,1779,1493,1865 size=700x195
2026-12-03 08:23:20 UTC  CROP  P24 P24_c01.jpg scan_box=361,1914,649,2010 size=700x233
2026-12-03 08:23:20 UTC  CROP  P25 P25_c01.jpg scan_box=934,2216,1262,2320 size=700x222
2026-12-03 08:24:23 UTC  READINGS  places=21 letters=41 seen_sha256=56f7b12d6d0892248634cf9f9a056697e9a81e1646bd16702f090ae369713b27
2026-12-03 08:28:08 UTC  APPLY  places=21 changed=5 page_sha256=f3a4aa37b7608c2a02bb575e05ec6ab9de2192713ec8fea32800bf8f4bdabc1e answers_sha256=31bac316a286abebc9b394251f49f833a6eead95cf6bbb92b00963734c8a8378 unknown_commands=0
2026-12-03 08:28:08 UTC  DONE  all conditions hold
```
