# How the run worked: QA08A_34_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_045

Page: cote 34, scan 45. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:24:45 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=0
2026-12-01 12:25:03 UTC  CROP  P01 P01_c01.jpg scan_box=618,29,860,153 size=700x359
2026-12-01 12:25:04 UTC  CROP  P01 P01_c02.jpg scan_box=851,64,1054,155 size=700x314
2026-12-01 12:25:04 UTC  CROP  P03 P03_c01.jpg scan_box=979,156,1271,251 size=700x228
2026-12-01 12:25:05 UTC  CROP  P04 P04_c01.jpg scan_box=814,254,1053,331 size=700x226
2026-12-01 12:25:05 UTC  CROP  P04 P04_c02.jpg scan_box=1034,242,1291,314 size=700x196
2026-12-01 12:25:06 UTC  CROP  P05 P05_c01.jpg scan_box=869,330,1210,421 size=700x187
2026-12-01 12:25:06 UTC  CROP  P06 P06_c01.jpg scan_box=1038,419,1255,494 size=700x242
2026-12-01 12:25:07 UTC  CROP  P07 P07_c01.jpg scan_box=1393,424,1583,499 size=700x276
2026-12-01 12:25:07 UTC  CROP  P12 P12_c01.jpg scan_box=1471,743,1569,811 size=700x486
2026-12-01 12:25:08 UTC  CROP  P15 P15_c01.jpg scan_box=1037,865,1588,924 size=700x75
2026-12-01 12:25:08 UTC  CROP  P17 P17_c01.jpg scan_box=1131,964,1444,1030 size=700x148
2026-12-01 12:25:09 UTC  CROP  P18 P18_c01.jpg scan_box=285,1065,386,1136 size=700x492
2026-12-01 12:27:01 UTC  CROP  P21 P21_c01.jpg scan_box=246,1100,965,1268 size=700x164 on=page.jpg
2026-12-01 12:27:02 UTC  CROP  P21 P21_c02.jpg scan_box=702,1108,1622,1238 size=700x99 on=page.jpg
2026-12-01 12:27:02 UTC  CROP  P22 P22_c01.jpg scan_box=235,1222,1026,1431 size=700x185 on=page.jpg
2026-12-01 12:27:03 UTC  CROP  P22 P22_c02.jpg scan_box=968,1218,1652,1427 size=700x214 on=page.jpg
2026-12-01 12:27:03 UTC  CROP  P22 P22_c03.jpg scan_box=265,1397,946,1606 size=700x215 on=page.jpg
2026-12-01 12:27:04 UTC  CROP  P22 P22_c04.jpg scan_box=911,1385,1652,1602 size=700x205 on=page.jpg
2026-12-01 12:27:13 UTC  CROP  P22 P22_c05.jpg scan_box=246,1564,1045,1773 size=700x183 on=page.jpg
2026-12-01 12:27:13 UTC  CROP  P22 P22_c06.jpg scan_box=957,1560,1652,1773 size=700x215 on=page.jpg
2026-12-01 12:27:14 UTC  CROP  P22 P22_c07.jpg scan_box=262,1731,1045,1898 size=700x149 on=page.jpg
2026-12-01 12:27:14 UTC  CROP  P22 P22_c08.jpg scan_box=945,1723,1614,1891 size=700x176 on=page.jpg
2026-12-01 12:27:15 UTC  CROP  P27 P27_c01.jpg scan_box=11,1385,327,1484 size=700x219 on=page.jpg
2026-12-01 12:27:15 UTC  CROP  P26 P26_c01.jpg scan_box=1082,2012,1534,2099 size=700x135 on=page.jpg
2026-12-01 12:27:35 UTC  CROP  P13 P13_c01.jpg scan_box=803,823,1165,880 size=700x110
2026-12-01 12:27:35 UTC  CROP  P14 P14_c01.jpg scan_box=1122,823,1578,889 size=700x101
2026-12-01 12:27:36 UTC  CROP  P27 P27_c02.jpg scan_box=7,1404,179,1469 size=700x265 on=page.jpg
2026-12-01 12:27:36 UTC  CROP  P21 P21_c03.jpg scan_box=235,1207,722,1298 size=700x131 on=page.jpg
2026-12-01 12:27:37 UTC  CROP  P22 P22_c09.jpg scan_box=968,1290,1527,1424 size=700x168 on=page.jpg
2026-12-01 12:28:15 UTC  READINGS  places=27 letters=44 seen_sha256=0cfcfc9993c5ea4b30f79e8e3c224f1a64fff46a6491d56ab75ee55fcd76ccbb
2026-12-01 12:28:30 UTC  CROP  P22 P22_c10.jpg scan_box=1367,1332,1645,1405 size=700x184 on=page.jpg
2026-12-01 12:28:30 UTC  CROP  P22 P22_c11.jpg scan_box=679,1655,934,1716 size=700x167 on=page.jpg
2026-12-01 12:28:31 UTC  CROP  P13 P13_c02.jpg scan_box=816,825,984,882 size=700x238
2026-12-01 12:28:31 UTC  CROP  P20 P20_c01.jpg scan_box=1044,1055,1604,1100 size=700x56
2026-12-01 12:28:32 UTC  CROP  P08 P08_c01.jpg scan_box=1139,510,1287,571 size=700x289
2026-12-01 12:28:32 UTC  CROP  P09 P09_c01.jpg scan_box=262,686,390,739 size=700x290
2026-12-01 12:29:33 UTC  APPLY  places=27 changed=13 page_sha256=1db3d24561fdccbe8c42ec4bcc62ec6d5d88d53362d48deb98b3dd503ba71d24 answers_sha256=fe81784571b68304d37064dc959d0e3810bd725b2af0458965e08ac789daf81a unknown_commands=0
2026-12-01 12:29:49 UTC  APPLY  places=27 changed=13 page_sha256=5e3d07baecd1ce3170115531bce04b351fc5f2f058842b2f0e285ea7d71e868b answers_sha256=eb1682707ca99a7f738dcfa69fc0a5d36b02f48fe4b8b91495cb9df973fbd952 unknown_commands=0
2026-12-01 12:30:08 UTC  DONE  all conditions hold
2026-12-01 13:02:59 UTC  DONE  all conditions hold
```
