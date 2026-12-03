# How the run worked: Q156x8_12_156-8_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_12_156-8_063

Page: cote 156-8, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:29:05 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=33
2026-12-03 14:29:25 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=33
2026-12-03 14:30:46 UTC  CROP  P01 P01_c01.jpg scan_box=420,105,493,188 size=616x700
2026-12-03 14:30:46 UTC  CROP  P02 P02_c01.jpg scan_box=661,100,737,171 size=700x654
2026-12-03 14:30:46 UTC  CROP  P04 P04_c01.jpg scan_box=1369,85,1459,157 size=700x560
2026-12-03 14:30:46 UTC  CROP  P05 P05_c01.jpg scan_box=513,283,597,360 size=700x642
2026-12-03 14:30:46 UTC  CROP  P08 P08_c01.jpg scan_box=542,358,635,425 size=700x504
2026-12-03 14:30:46 UTC  CROP  P12 P12_c01.jpg scan_box=447,556,629,614 size=700x223
2026-12-03 14:30:46 UTC  CROP  P13 P13_c01.jpg scan_box=709,518,950,599 size=700x235
2026-12-03 14:30:47 UTC  CROP  P13 P13_c02.jpg scan_box=319,651,386,713 size=700x648 on=G02
2026-12-03 14:30:47 UTC  CROP  P14 P14_c01.jpg scan_box=729,624,897,691 size=700x279
2026-12-03 14:30:47 UTC  CROP  P16 P16_c01.jpg scan_box=897,716,1136,797 size=700x237
2026-12-03 14:30:47 UTC  CROP  P18 P18_c01.jpg scan_box=719,822,959,896 size=700x216
2026-12-03 14:30:47 UTC  CROP  P19 P19_c01.jpg scan_box=1261,784,1328,862 size=601x700
2026-12-03 14:30:47 UTC  CROP  P20 P20_c01.jpg scan_box=559,893,1083,1008 size=700x154
2026-12-03 14:30:47 UTC  CROP  P22 P22_c01.jpg scan_box=762,967,1193,1069 size=700x166
2026-12-03 14:30:48 UTC  CROP  P24 P24_c01.jpg scan_box=580,1280,770,1354 size=700x273
2026-12-03 14:30:48 UTC  CROP  P25 P25_c01.jpg scan_box=1100,1284,1486,1378 size=700x170
2026-12-03 14:30:48 UTC  CROP  P26 P26_c01.jpg scan_box=349,1563,811,1640 size=700x117
2026-12-03 14:30:48 UTC  CROP  P27 P27_c01.jpg scan_box=895,1522,973,1597 size=700x673
2026-12-03 14:30:48 UTC  CROP  P28 P28_c01.jpg scan_box=1084,1507,1166,1597 size=638x700
2026-12-03 14:30:48 UTC  CROP  P29 P29_c01.jpg scan_box=341,1683,888,1802 size=700x152
2026-12-03 14:30:49 UTC  CROP  P30 P30_c01.jpg scan_box=705,1787,838,1846 size=700x311
2026-12-03 14:30:49 UTC  CROP  P31 P31_c01.jpg scan_box=606,1847,1099,1939 size=700x131
2026-12-03 14:30:49 UTC  CROP  P31 P31_c02.jpg scan_box=599,1934,1125,2019 size=700x113
2026-12-03 14:30:49 UTC  CROP  P32 P32_c01.jpg scan_box=956,2032,1095,2086 size=700x272
2026-12-03 14:31:47 UTC  READINGS  places=25 letters=46 seen_sha256=7064795a6e99ebea903154b0f40966ceb10adb4280da4b84e32654684ba2b3e7
2026-12-03 14:32:47 UTC  CROP  X01 X01_c01.jpg scan_box=1462,192,1544,241 size=700x418 on=G01
2026-12-03 14:32:48 UTC  CROP  X02 X02_c01.jpg scan_box=349,1482,601,1556 size=700x206 on=G04
2026-12-03 14:32:48 UTC  CROP  X03 X03_c01.jpg scan_box=549,2025,770,2100 size=700x238 on=G05
2026-12-03 14:34:24 UTC  APPLY  places=25 changed=11 page_sha256=bc6f6ce857d5c009760ccc6f5b71e60da5b51b0a5d632b3d31cdb21e04a10590 answers_sha256=ebfeb12942e48b34b8167d64f44a484b7f1fccf60ec16e56e503b9e2ce13d6dc unknown_commands=0
2026-12-03 14:34:24 UTC  DONE  all conditions hold
2026-12-03 14:41:44 UTC  DONE  all conditions hold
2026-12-03 14:49:04 UTC  DONE  all conditions hold
```
