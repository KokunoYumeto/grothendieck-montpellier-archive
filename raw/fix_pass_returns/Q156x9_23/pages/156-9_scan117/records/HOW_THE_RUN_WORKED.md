# How the run worked: Q156x9_23_156-9_117

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_23_156-9_117

Page: cote 156-9, scan 117. Written by tools/done.py from out/progress.log, 2026-12-03 14:20:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:15:51 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=16
2026-12-03 14:16:42 UTC  CROP  P01 P01_c01.jpg scan_box=1088,126,1229,292 size=595x700
2026-12-03 14:16:42 UTC  CROP  P02 P02_c01.jpg scan_box=586,263,924,423 size=700x331
2026-12-03 14:16:43 UTC  CROP  P03 P03_c01.jpg scan_box=916,270,1013,367 size=700x700
2026-12-03 14:16:43 UTC  CROP  P04 P04_c01.jpg scan_box=480,466,743,588 size=700x325
2026-12-03 14:16:43 UTC  CROP  P05 P05_c01.jpg scan_box=1403,432,1624,543 size=700x352
2026-12-03 14:16:43 UTC  CROP  P05 P05_c02.jpg scan_box=1342,293,1666,460 size=700x361
2026-12-03 14:16:43 UTC  CROP  P06 P06_c01.jpg scan_box=948,542,1265,675 size=700x294
2026-12-03 14:16:43 UTC  CROP  P07 P07_c01.jpg scan_box=1308,546,1469,621 size=700x326
2026-12-03 14:16:43 UTC  CROP  P09 P09_c01.jpg scan_box=1133,847,1485,952 size=700x209
2026-12-03 14:16:44 UTC  CROP  P10 P10_c01.jpg scan_box=1093,938,1340,1057 size=700x337
2026-12-03 14:16:44 UTC  CROP  P11 P11_c01.jpg scan_box=250,1121,506,1220 size=700x271
2026-12-03 14:16:44 UTC  CROP  P12 P12_c01.jpg scan_box=263,1165,825,1348 size=700x228
2026-12-03 14:16:44 UTC  CROP  P13 P13_c01.jpg scan_box=1391,1096,1663,1213 size=700x301
2026-12-03 14:16:44 UTC  CROP  P15 P15_c01.jpg scan_box=830,1347,1395,1490 size=700x177
2026-12-03 14:16:44 UTC  CROP  P16 P16_c01.jpg scan_box=834,1775,1162,1863 size=700x188
2026-12-03 14:16:45 UTC  CROP  P16 P16_c02.jpg scan_box=1175,1739,1640,1827 size=700x132
2026-12-03 14:16:45 UTC  CROP  P16 P16_c03.jpg scan_box=686,1874,1136,1975 size=700x157
2026-12-03 14:17:53 UTC  CROP  P16 P16_c04.jpg scan_box=267,1819,624,1983 size=700x322
2026-12-03 14:18:13 UTC  READINGS  places=14 letters=24 seen_sha256=676ad5feeea148fe70db7136b9fe7a6550da20c0ddbe93954ca80542f309b8b2
2026-12-03 14:20:15 UTC  APPLY  places=14 changed=9 page_sha256=daf196b2d845cb4894a22e358586044e4ab1c9689aac5cb3383840915e4d2055 answers_sha256=2ed76345c2201fcb922b8d038d0629f11b7608a3062d89ee1df0adfe0f1431e8 unknown_commands=0
2026-12-03 14:20:15 UTC  DONE  all conditions hold
```
