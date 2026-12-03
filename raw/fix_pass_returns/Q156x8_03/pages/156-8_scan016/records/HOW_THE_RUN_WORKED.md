# How the run worked: Q156x8_03_156-8_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_03_156-8_016

Page: cote 156-8, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 09:03:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| PLAIN | 1 |
| SKELETON | 12 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:58:02 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=31
2026-12-03 08:59:03 UTC  CROP  P01 P01_c01.jpg scan_box=247,118,380,214 size=700x505
2026-12-03 08:59:03 UTC  CROP  P02 P02_c01.jpg scan_box=405,96,509,207 size=656x700
2026-12-03 08:59:03 UTC  CROP  P03 P03_c01.jpg scan_box=964,120,1197,206 size=700x258
2026-12-03 08:59:04 UTC  CROP  P05 P05_c01.jpg scan_box=476,325,653,408 size=700x328
2026-12-03 08:59:04 UTC  CROP  P06 P06_c01.jpg scan_box=1228,391,1337,500 size=700x700
2026-12-03 08:59:04 UTC  CROP  P07 P07_c01.jpg scan_box=855,510,1276,573 size=700x105
2026-12-03 08:59:04 UTC  CROP  P08 P08_c01.jpg scan_box=298,619,422,703 size=700x474
2026-12-03 08:59:04 UTC  CROP  P09 P09_c01.jpg scan_box=931,554,1440,622 size=700x94
2026-12-03 08:59:04 UTC  CROP  P10 P10_c01.jpg scan_box=410,704,671,812 size=700x290
2026-12-03 08:59:05 UTC  CROP  P11 P11_c01.jpg scan_box=1140,672,1397,770 size=700x267
2026-12-03 08:59:05 UTC  CROP  P12 P12_c01.jpg scan_box=635,954,846,1062 size=700x358
2026-12-03 08:59:05 UTC  CROP  P13 P13_c01.jpg scan_box=1083,867,1628,1028 size=700x207
2026-12-03 08:59:05 UTC  CROP  P14 P14_c01.jpg scan_box=1461,1011,1661,1104 size=700x326
2026-12-03 08:59:05 UTC  CROP  P15 P15_c01.jpg scan_box=299,1166,494,1252 size=700x309
2026-12-03 08:59:05 UTC  CROP  P16 P16_c01.jpg scan_box=671,1222,849,1317 size=700x374
2026-12-03 08:59:05 UTC  CROP  P17 P17_c01.jpg scan_box=874,1217,1036,1308 size=700x393
2026-12-03 08:59:06 UTC  CROP  P18 P18_c01.jpg scan_box=1097,1142,1664,1246 size=700x128
2026-12-03 08:59:06 UTC  CROP  P19 P19_c01.jpg scan_box=1152,1350,1366,1434 size=700x275
2026-12-03 08:59:06 UTC  CROP  P20 P20_c01.jpg scan_box=327,1594,604,1703 size=700x275
2026-12-03 08:59:06 UTC  CROP  P21 P21_c01.jpg scan_box=1185,1558,1266,1644 size=659x700
2026-12-03 08:59:06 UTC  CROP  P22 P22_c01.jpg scan_box=329,1795,634,1889 size=700x216
2026-12-03 08:59:06 UTC  CROP  P25 P25_c01.jpg scan_box=356,2156,431,2248 size=571x700
2026-12-03 08:59:06 UTC  CROP  P26 P26_c01.jpg scan_box=1360,2100,1584,2178 size=700x244
2026-12-03 08:59:07 UTC  CROP  P27 P27_c01.jpg scan_box=1409,2182,1544,2235 size=700x275
2026-12-03 08:59:07 UTC  CROP  P28 P28_c01.jpg scan_box=963,2252,1075,2322 size=700x438
2026-12-03 08:59:07 UTC  CROP  P29 P29_c01.jpg scan_box=1076,2244,1150,2315 size=700x672
2026-12-03 08:59:07 UTC  CROP  P30 P30_c01.jpg scan_box=1152,2247,1269,2321 size=700x443
2026-12-03 08:59:07 UTC  CROP  P31 P31_c01.jpg scan_box=1393,2249,1664,2322 size=700x189
2026-12-03 08:59:07 UTC  CROP  P32 P32_c01.jpg scan_box=6,269,407,571 size=700x527
2026-12-03 08:59:07 UTC  CROP  P33 P33_c01.jpg scan_box=99,2108,365,2348 size=700x632 on=G05
2026-12-03 08:59:44 UTC  CROP  P32 P32_c02.jpg scan_box=7,87,507,627 size=648x700 on=page.jpg
2026-12-03 08:59:44 UTC  CROP  P33 P33_c02.jpg scan_box=7,1943,495,2339 size=700x568 on=page.jpg
2026-12-03 08:59:45 UTC  CROP  X01 X01_c01.jpg scan_box=601,1161,678,1215 size=700x491 on=G02
2026-12-03 09:00:51 UTC  READINGS  places=30 letters=59 seen_sha256=e14b79c8a7c8bab6eff20bd5dc44805dce5f8c589675a16505a5e11d0a9aeba7
2026-12-03 09:03:17 UTC  APPLY  places=30 changed=14 page_sha256=d9c32f95679d3909d28cf8d16e9c58a1d7d2ab592b4e51341dbac56439546740 answers_sha256=7bc993fa6c60ccff6728079ce55eed3d4278909885a1131989abe3a87462b06c unknown_commands=0
2026-12-03 09:03:17 UTC  DONE  all conditions hold
```
