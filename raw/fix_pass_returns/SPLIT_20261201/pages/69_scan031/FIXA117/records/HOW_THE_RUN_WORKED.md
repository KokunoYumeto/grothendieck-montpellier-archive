# How the run worked: FIXA117_69_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_031

Page: cote 69, scan 31. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:32:04 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=15
2026-12-01 15:32:39 UTC  CROP  P01 P01_c01.jpg scan_box=607,102,730,190 size=700x501
2026-12-01 15:32:39 UTC  CROP  P02 P02_c01.jpg scan_box=228,175,568,262 size=700x179
2026-12-01 15:32:39 UTC  CROP  P03 P03_c01.jpg scan_box=962,182,1205,257 size=700x216
2026-12-01 15:32:40 UTC  CROP  P04 P04_c01.jpg scan_box=711,280,833,366 size=700x493
2026-12-01 15:32:40 UTC  CROP  P05 P05_c01.jpg scan_box=216,364,657,463 size=700x157
2026-12-01 15:32:40 UTC  CROP  P07 P07_c01.jpg scan_box=688,537,770,609 size=700x615
2026-12-01 15:32:40 UTC  CROP  P08 P08_c01.jpg scan_box=825,618,1187,669 size=700x99
2026-12-01 15:32:40 UTC  CROP  P09 P09_c01.jpg scan_box=964,647,1382,714 size=700x112
2026-12-01 15:32:40 UTC  CROP  P10 P10_c01.jpg scan_box=255,706,821,765 size=700x73
2026-12-01 15:32:40 UTC  CROP  P10 P10_c02.jpg scan_box=811,701,1391,756 size=700x66
2026-12-01 15:32:40 UTC  CROP  P11 P11_c01.jpg scan_box=426,901,489,984 size=531x700
2026-12-01 15:32:40 UTC  CROP  P12 P12_c01.jpg scan_box=568,897,633,981 size=542x700
2026-12-01 15:32:40 UTC  CROP  P13 P13_c01.jpg scan_box=268,995,580,1108 size=700x254
2026-12-01 15:32:40 UTC  CROP  P14 P14_c01.jpg scan_box=1014,1070,1319,1164 size=700x216
2026-12-01 15:32:40 UTC  CROP  P16 P16_c01.jpg scan_box=615,1296,827,1374 size=700x258
2026-12-01 15:32:40 UTC  CROP  P17 P17_c01.jpg scan_box=687,1370,1226,1473 size=700x134
2026-12-01 15:32:40 UTC  CROP  P18 P18_c01.jpg scan_box=37,636,253,910 size=552x700
2026-12-01 15:32:40 UTC  CROP  P18 P18_c02.jpg scan_box=37,894,253,1151 size=588x700
2026-12-01 15:32:40 UTC  CROP  P18 P18_c03.jpg scan_box=3,584,305,1190 size=349x700 on=page.jpg
2026-12-01 15:33:10 UTC  CROP  P09 P09_c02.jpg scan_box=942,630,1082,717 size=700x435 on=G02
2026-12-01 15:33:10 UTC  CROP  P09 P09_c03.jpg scan_box=1163,650,1387,715 size=700x203 on=G02
2026-12-01 15:33:10 UTC  CROP  P10 P10_c03.jpg scan_box=253,689,1392,769 size=700x49 on=G02
2026-12-01 15:33:10 UTC  CROP  P05 P05_c02.jpg scan_box=557,366,655,456 size=700x643 on=G01
2026-12-01 15:33:10 UTC  CROP  P05 P05_c03.jpg scan_box=372,371,482,457 size=700x547 on=G01
2026-12-01 15:33:31 UTC  CROP  P10 P10_c04.jpg scan_box=262,699,676,760 size=700x103 on=G02
2026-12-01 15:33:31 UTC  CROP  P10 P10_c05.jpg scan_box=673,696,1148,758 size=700x91 on=G02
2026-12-01 15:33:31 UTC  CROP  P10 P10_c06.jpg scan_box=1129,696,1397,759 size=700x165 on=G02
2026-12-01 15:33:31 UTC  CROP  P05 P05_c04.jpg scan_box=499,376,590,449 size=700x562 on=G01
2026-12-01 15:33:31 UTC  CROP  P13 P13_c02.jpg scan_box=269,971,450,1104 size=700x514 on=G03
2026-12-01 15:34:04 UTC  READINGS  places=16 letters=26 seen_sha256=cc956c86ee2e9e252c2ac43dd4baa956262f3275e851a1ca0f5b4f6e7513ba23
2026-12-01 15:34:28 UTC  CROP  P05 P05_c05.jpg scan_box=421,380,548,450 size=700x386 on=G01
2026-12-01 15:34:28 UTC  CROP  P05 P05_c06.jpg scan_box=383,371,504,449 size=700x451 on=G01
2026-12-01 15:34:28 UTC  CROP  P09 P09_c04.jpg scan_box=1209,655,1373,715 size=700x256 on=G02
2026-12-01 15:34:28 UTC  CROP  P08 P08_c02.jpg scan_box=840,611,1188,671 size=700x121 on=G02
2026-12-01 15:34:28 UTC  CROP  P18 P18_c04.jpg scan_box=0,499,301,1209 size=297x700 on=page.jpg
2026-12-01 15:35:47 UTC  APPLY  places=16 changed=6 page_sha256=a4d0cbd81c5cfaccc9dad7dabee38b155b2ec9193e08a4f1545f358a25c4559d answers_sha256=928f4ac4a0f0602c67a4e825810100b6c9db6f855dc16e4fbb82d5c895be3301 unknown_commands=0
2026-12-01 15:36:10 UTC  DONE  all conditions hold
2026-12-01 15:44:46 UTC  DONE  all conditions hold
```
