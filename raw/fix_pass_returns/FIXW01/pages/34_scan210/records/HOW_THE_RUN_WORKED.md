# How the run worked: FIXW01_34_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXW01_34_210

Page: cote 34, scan 210. Written by tools/done.py from out/progress.log, 2026-11-30 13:33:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-11-30 13:14:17 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=21
2026-11-30 13:14:37 UTC  CROP  P01 P01_c01.jpg scan_box=511,298,581,353 size=700x550
2026-11-30 13:14:37 UTC  CROP  P02 P02_c01.jpg scan_box=759,361,975,414 size=700x172
2026-11-30 13:14:37 UTC  CROP  P03 P03_c01.jpg scan_box=943,491,1044,545 size=700x374
2026-11-30 13:14:38 UTC  CROP  P04 P04_c01.jpg scan_box=744,559,956,609 size=700x165
2026-11-30 13:14:38 UTC  CROP  P05 P05_c01.jpg scan_box=669,787,743,854 size=700x634
2026-11-30 13:14:38 UTC  CROP  P06 P06_c01.jpg scan_box=977,863,1156,911 size=700x188
2026-11-30 13:14:38 UTC  CROP  P07 P07_c01.jpg scan_box=787,986,920,1058 size=700x379
2026-11-30 13:14:38 UTC  CROP  P08 P08_c01.jpg scan_box=1366,980,1439,1045 size=700x623
2026-11-30 13:16:05 UTC  CROP  P09 P09_c01.jpg scan_box=737,1151,1098,1223 size=700x140
2026-11-30 13:16:05 UTC  CROP  P10 P10_c01.jpg scan_box=905,1258,1127,1316 size=700x183
2026-11-30 13:16:05 UTC  CROP  P11 P11_c01.jpg scan_box=1390,1323,1542,1386 size=700x290
2026-11-30 13:16:05 UTC  CROP  P12 P12_c01.jpg scan_box=644,1393,799,1459 size=700x298
2026-11-30 13:16:06 UTC  CROP  P13 P13_c01.jpg scan_box=1071,1383,1137,1445 size=700x658
2026-11-30 13:16:06 UTC  CROP  P14 P14_c01.jpg scan_box=1079,1451,1156,1502 size=700x464
2026-11-30 13:16:06 UTC  CROP  P15 P15_c01.jpg scan_box=579,1512,781,1581 size=700x239
2026-11-30 13:16:06 UTC  CROP  P16 P16_c01.jpg scan_box=861,1520,939,1585 size=700x583
2026-11-30 13:16:14 UTC  CROP  P17 P17_c01.jpg scan_box=324,1578,541,1658 size=700x258 on=G05
2026-11-30 13:16:14 UTC  CROP  P18 P18_c01.jpg scan_box=912,1568,1121,1655 size=700x291
2026-11-30 13:16:14 UTC  CROP  P19 P19_c01.jpg scan_box=1209,1580,1377,1659 size=700x329
2026-11-30 13:16:15 UTC  CROP  P20 P20_c01.jpg scan_box=406,1679,778,1748 size=700x130
2026-11-30 13:16:15 UTC  CROP  P20 P20_c02.jpg scan_box=594,1759,853,1835 size=700x205
2026-11-30 13:16:15 UTC  CROP  P20 P20_c03.jpg scan_box=851,1746,1073,1835 size=700x281
2026-11-30 13:16:15 UTC  CROP  P20 P20_c04.jpg scan_box=1070,1742,1358,1837 size=700x231
2026-11-30 13:16:15 UTC  CROP  P21 P21_c01.jpg scan_box=950,1856,1050,1915 size=700x413
2026-11-30 13:16:33 UTC  CROP  P18 P18_c02.jpg scan_box=944,1581,999,1639 size=664x700
2026-11-30 13:16:33 UTC  CROP  P06 P06_c02.jpg scan_box=993,773,1101,846 size=700x473
2026-11-30 13:16:44 UTC  CROP  P06 P06_c03.jpg scan_box=1039,871,1108,903 size=700x325
2026-11-30 13:17:04 UTC  READINGS  places=21 letters=21 seen_sha256=6367806f68538fe8278cc9b8f49e1fa5bb626a4629e17c44d41b06a46c5e15ea
2026-11-30 13:17:27 UTC  APPLY  places=21 changed=5 page_sha256=0dfdd52ba696a3a18f98ef2c06b3446bc697eea1e4e47b7d8eb00a15095eb301 answers_sha256=a91a5dcedd86a89525590e0b5cdaec42449c9903b4ea0cf8dd7f9b4e9f3de228 unknown_commands=0
2026-11-30 13:17:27 UTC  DONE  all conditions hold
2026-11-30 13:33:03 UTC  DONE  all conditions hold
```
