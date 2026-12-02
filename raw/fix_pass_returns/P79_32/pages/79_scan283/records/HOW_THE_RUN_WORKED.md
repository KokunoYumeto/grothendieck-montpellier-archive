# How the run worked: P79_32_79_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_32_79_283

Page: cote 79, scan 283. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:48 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=10
2026-12-02 08:04:36 UTC  CROP  P01 P01_c01.jpg scan_box=1124,18,1626,83 size=700x91
2026-12-02 08:04:36 UTC  CROP  P01 P01_c02.jpg scan_box=1120,79,1510,166 size=700x156
2026-12-02 08:04:36 UTC  CROP  P02 P02_c01.jpg scan_box=290,119,378,199 size=700x636 on=page.jpg
2026-12-02 08:04:36 UTC  CROP  P03 P03_c01.jpg scan_box=286,565,385,638 size=700x516
2026-12-02 08:04:37 UTC  CROP  P04 P04_c01.jpg scan_box=775,101,871,180 size=700x576 on=G01
2026-12-02 08:04:37 UTC  CROP  P05 P05_c01.jpg scan_box=744,575,829,649 size=700x609
2026-12-02 08:04:37 UTC  CROP  P06 P06_c01.jpg scan_box=1019,353,1111,475 size=528x700
2026-12-02 08:04:37 UTC  CROP  P07 P07_c01.jpg scan_box=503,25,642,164 size=700x700 on=G01
2026-12-02 08:04:37 UTC  CROP  P08 P08_c01.jpg scan_box=513,565,627,631 size=700x405
2026-12-02 08:04:37 UTC  CROP  P09 P09_c01.jpg scan_box=526,651,633,709 size=700x379
2026-12-02 08:04:37 UTC  CROP  P10 P10_c01.jpg scan_box=1042,477,1451,597 size=700x205
2026-12-02 08:04:38 UTC  CROP  P11 P11_c01.jpg scan_box=1202,744,1381,872 size=700x501 on=page.jpg
2026-12-02 08:04:38 UTC  CROP  P13 P13_c01.jpg scan_box=626,979,744,1071 size=700x546
2026-12-02 08:04:38 UTC  CROP  P13 P13_c02.jpg scan_box=552,1062,658,1134 size=700x475
2026-12-02 08:04:38 UTC  CROP  P14 P14_c01.jpg scan_box=563,1240,653,1314 size=700x576
2026-12-02 08:04:38 UTC  CROP  P16 P16_c01.jpg scan_box=777,1672,989,1893 size=671x700
2026-12-02 08:04:38 UTC  CROP  P17 P17_c01.jpg scan_box=672,1889,1021,2021 size=700x265
2026-12-02 08:04:38 UTC  CROP  P17 P17_c02.jpg scan_box=682,2007,1030,2124 size=700x235
2026-12-02 08:04:38 UTC  CROP  P17 P17_c03.jpg scan_box=773,2122,1203,2320 size=700x322
2026-12-02 08:04:39 UTC  CROP  P20 P20_c01.jpg scan_box=1409,1390,1628,1904 size=298x700
2026-12-02 08:04:39 UTC  CROP  P20 P20_c02.jpg scan_box=1409,1860,1640,2358 size=325x700
2026-12-02 08:05:56 UTC  READINGS  places=16 letters=32 seen_sha256=f01cf72c9e4a99d76aeb6acec2c4c31baa73de3c6d76879318e88c7696e2b9dd
2026-12-02 08:08:23 UTC  CROP  P17 P17_c04.jpg scan_box=1082,2190,1161,2288 size=564x700
2026-12-02 08:10:27 UTC  APPLY  places=16 changed=6 page_sha256=27e05439f81e9cda2a286583200724dfc8a9efe78a03200a1aa94c413bddc55e answers_sha256=fe052029bd4d91e3ba84ec2e1c9550a24e96dd0f0e9c2406baced423e8eba2d4 unknown_commands=0
2026-12-02 08:10:28 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:10:49 UTC  CROP  P15 P15_c01.jpg scan_box=1209,1492,1437,1606 size=700x350
2026-12-02 08:11:14 UTC  APPLY  places=16 changed=6 page_sha256=4fe2ac03ed3913198ab6dd00fbbec594395146d279df8dbe410e9f85c19eb4f6 answers_sha256=fe052029bd4d91e3ba84ec2e1c9550a24e96dd0f0e9c2406baced423e8eba2d4 unknown_commands=0
2026-12-02 08:11:14 UTC  DONE  all conditions hold
2026-12-02 08:31:36 UTC  DONE  all conditions hold
```
