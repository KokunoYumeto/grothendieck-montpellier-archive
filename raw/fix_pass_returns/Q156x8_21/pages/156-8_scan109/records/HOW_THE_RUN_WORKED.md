# How the run worked: Q156x8_21_156-8_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_21_156-8_109

Page: cote 156-8, scan 109. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:34:51 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=23
2026-12-03 14:36:20 UTC  CROP  P01 P01_c01.jpg scan_box=1355,122,1436,197 size=700x648
2026-12-03 14:36:21 UTC  CROP  P02 P02_c01.jpg scan_box=668,231,1035,296 size=700x124
2026-12-03 14:36:21 UTC  CROP  P03 P03_c01.jpg scan_box=608,310,713,400 size=700x600
2026-12-03 14:36:21 UTC  CROP  P04 P04_c01.jpg scan_box=1017,298,1093,391 size=572x700
2026-12-03 14:36:21 UTC  CROP  P05 P05_c01.jpg scan_box=619,448,796,564 size=700x459
2026-12-03 14:36:21 UTC  CROP  P05 P05_c02.jpg scan_box=811,434,1283,545 size=700x165
2026-12-03 14:36:21 UTC  CROP  P07 P07_c01.jpg scan_box=1204,833,1310,920 size=700x575
2026-12-03 14:36:22 UTC  CROP  P07 P07_c02.jpg scan_box=1346,833,1489,925 size=700x450
2026-12-03 14:36:22 UTC  CROP  P08 P08_c01.jpg scan_box=977,927,1134,1031 size=700x464
2026-12-03 14:36:22 UTC  CROP  P09 P09_c01.jpg scan_box=1152,934,1362,1034 size=700x333
2026-12-03 14:36:22 UTC  CROP  P12 P12_c01.jpg scan_box=1445,1039,1638,1149 size=700x399
2026-12-03 14:36:22 UTC  CROP  P13 P13_c01.jpg scan_box=702,1141,1069,1227 size=700x164
2026-12-03 14:36:22 UTC  CROP  P14 P14_c01.jpg scan_box=558,1344,692,1434 size=700x470
2026-12-03 14:36:22 UTC  CROP  P14 P14_c02.jpg scan_box=744,1355,1089,1436 size=700x164
2026-12-03 14:36:23 UTC  CROP  P15 P15_c01.jpg scan_box=462,1541,753,1645 size=700x250
2026-12-03 14:36:23 UTC  CROP  P16 P16_c01.jpg scan_box=629,1875,980,1964 size=700x177
2026-12-03 14:36:23 UTC  CROP  P17 P17_c01.jpg scan_box=502,1959,876,2068 size=700x204
2026-12-03 14:36:23 UTC  CROP  P18 P18_c01.jpg scan_box=879,2114,999,2174 size=700x350
2026-12-03 14:36:23 UTC  CROP  P19 P19_c01.jpg scan_box=1109,2090,1212,2172 size=700x557
2026-12-03 14:36:23 UTC  CROP  P20 P20_c01.jpg scan_box=1475,2085,1617,2172 size=700x429
2026-12-03 14:36:24 UTC  CROP  P21 P21_c01.jpg scan_box=469,2189,911,2270 size=700x128
2026-12-03 14:36:24 UTC  CROP  P22 P22_c01.jpg scan_box=336,2254,651,2347 size=700x207
2026-12-03 14:36:24 UTC  CROP  P23 P23_c01.jpg scan_box=1311,2255,1646,2345 size=700x188
2026-12-03 14:36:24 UTC  CROP  P24 P24_c01.jpg scan_box=15,967,343,1151 size=700x393
2026-12-03 14:38:42 UTC  READINGS  places=21 letters=38 seen_sha256=df6ada59a15d60a4e80bdc6fa1f209966d49550ddc637bf8f775924cb5623725
2026-12-03 14:39:18 UTC  CROP  X01 X01_c01.jpg scan_box=343,1056,747,1185 size=700x224 on=G02
2026-12-03 14:39:19 UTC  CROP  X02 X02_c01.jpg scan_box=956,1047,1090,1145 size=700x512 on=G02
2026-12-03 14:44:24 UTC  APPLY  places=21 changed=15 page_sha256=91c34aa3a4f429b7f613dd57b841b118cb6d4037e865900188f0a3118b416436 answers_sha256=028ea9f36cb94e09ce8f32c637b03ea620d2279f1a1045060a9483e2e101b49d unknown_commands=0
2026-12-03 14:44:24 UTC  DONE  all conditions hold
2026-12-03 14:46:45 UTC  DONE  all conditions hold
```
