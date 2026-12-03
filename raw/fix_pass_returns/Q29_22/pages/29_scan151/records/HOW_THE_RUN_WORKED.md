# How the run worked: Q29_22_29_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_22_29_151

Page: cote 29, scan 151. Written by tools/done.py from out/progress.log, 2026-12-03 20:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:38:15 UTC  PLACES  places=12 pictures=5 his=2 placed_by_map=15
2026-12-03 20:38:32 UTC  CROP  P01 P01_c01.jpg scan_box=1187,216,1333,288 size=700x345
2026-12-03 20:38:32 UTC  CROP  P02 P02_c01.jpg scan_box=1327,228,1478,297 size=700x320
2026-12-03 20:38:32 UTC  CROP  P03 P03_c01.jpg scan_box=1414,334,1617,411 size=700x266
2026-12-03 20:38:33 UTC  CROP  P03 P03_c02.jpg scan_box=824,414,1216,497 size=700x148
2026-12-03 20:38:33 UTC  CROP  P04 P04_c01.jpg scan_box=1244,486,1385,557 size=700x352
2026-12-03 20:38:33 UTC  CROP  P07 P07_c01.jpg scan_box=860,650,1068,733 size=700x279
2026-12-03 20:38:33 UTC  CROP  P08 P08_c01.jpg scan_box=1074,663,1164,720 size=700x443
2026-12-03 20:38:33 UTC  CROP  P09 P09_c01.jpg scan_box=1187,671,1328,736 size=700x323
2026-12-03 20:38:33 UTC  CROP  P10 P10_c01.jpg scan_box=879,730,1109,797 size=700x204
2026-12-03 20:38:33 UTC  CROP  P11 P11_c01.jpg scan_box=298,729,467,815 size=700x356
2026-12-03 20:38:33 UTC  CROP  P11 P11_c02.jpg scan_box=438,838,732,1036 size=700x471
2026-12-03 20:38:33 UTC  CROP  P13 P13_c01.jpg scan_box=990,1300,1416,1413 size=700x186
2026-12-03 20:38:33 UTC  CROP  P13 P13_c02.jpg scan_box=1365,1336,1667,1536 size=700x464
2026-12-03 20:38:34 UTC  CROP  P13 P13_c03.jpg scan_box=686,1549,1126,1679 size=700x207
2026-12-03 20:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=420,1739,798,1858 size=700x220
2026-12-03 20:38:34 UTC  CROP  P15 P15_c01.jpg scan_box=938,1720,1383,1826 size=700x167
2026-12-03 20:38:34 UTC  CROP  P15 P15_c02.jpg scan_box=960,1861,1367,1950 size=700x153
2026-12-03 20:38:45 UTC  CROP  P13 P13_c04.jpg scan_box=1008,1298,1105,1387 size=700x642
2026-12-03 20:39:02 UTC  READINGS  places=12 letters=23 seen_sha256=8b33bfbc3167a3fb1c67840b98ea5a90aca63beacda123c04cbd3edf14b512d6
2026-12-03 20:39:52 UTC  APPLY  places=12 changed=7 page_sha256=841ae2f8bea2e043602f8461db422c764439c331158dd3edefb3e9e7d060329e answers_sha256=38382698b4de36f1d18be810f01d3a23431a6f0dfc62379da36c9ba95fc30e4f unknown_commands=0
2026-12-03 20:39:52 UTC  DONE  all conditions hold
2026-12-03 20:49:43 UTC  DONE  all conditions hold
```
