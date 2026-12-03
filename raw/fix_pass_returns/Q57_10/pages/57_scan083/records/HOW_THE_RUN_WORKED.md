# How the run worked: Q57_10_57_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_10_57_083

Page: cote 57, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:01:51 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-03 15:02:58 UTC  CROP  P01 P01_c01.jpg scan_box=835,53,1150,185 size=700x293
2026-12-03 15:02:58 UTC  CROP  P01 P01_c02.jpg scan_box=1225,182,1343,255 size=700x433
2026-12-03 15:02:58 UTC  CROP  P02 P02_c01.jpg scan_box=262,329,420,415 size=700x381
2026-12-03 15:02:58 UTC  CROP  P03 P03_c01.jpg scan_box=814,296,990,395 size=700x394
2026-12-03 15:02:58 UTC  CROP  P04 P04_c01.jpg scan_box=994,413,1073,497 size=658x700
2026-12-03 15:02:59 UTC  CROP  P05 P05_c01.jpg scan_box=1061,538,1182,613 size=700x434
2026-12-03 15:02:59 UTC  CROP  P07 P07_c01.jpg scan_box=450,599,716,679 size=700x211
2026-12-03 15:02:59 UTC  CROP  P07 P07_c02.jpg scan_box=763,588,1433,668 size=700x84
2026-12-03 15:02:59 UTC  CROP  P08 P08_c01.jpg scan_box=722,649,898,728 size=700x314
2026-12-03 15:02:59 UTC  CROP  P09 P09_c01.jpg scan_box=921,653,1279,726 size=700x143
2026-12-03 15:02:59 UTC  CROP  P11 P11_c01.jpg scan_box=109,782,217,952 size=445x700
2026-12-03 15:03:00 UTC  CROP  P12 P12_c01.jpg scan_box=634,962,823,1067 size=700x389
2026-12-03 15:03:00 UTC  CROP  P13 P13_c01.jpg scan_box=415,1210,666,1375 size=700x460
2026-12-03 15:03:00 UTC  CROP  P15 P15_c01.jpg scan_box=930,1375,1403,1465 size=700x133
2026-12-03 15:03:00 UTC  CROP  P18 P18_c01.jpg scan_box=974,1487,1082,1566 size=700x512
2026-12-03 15:03:00 UTC  CROP  P20 P20_c01.jpg scan_box=320,1832,589,1923 size=700x237
2026-12-03 15:03:01 UTC  CROP  P22 P22_c01.jpg scan_box=728,1991,860,2058 size=700x355
2026-12-03 15:03:01 UTC  CROP  X01 X01_c01.jpg scan_box=14,555,351,801 size=700x511 on=G01
2026-12-03 15:04:50 UTC  READINGS  places=15 letters=29 seen_sha256=c27a1d105597b1332843dd057e0954d1df26360aa94aff9c4e1e57b1572e1407
2026-12-03 15:06:31 UTC  CROP  P03 P03_c02.jpg scan_box=1180,305,1350,407 size=700x420
2026-12-03 15:06:31 UTC  CROP  P12 P12_c02.jpg scan_box=836,966,1020,1068 size=700x388
2026-12-03 15:09:06 UTC  APPLY  places=15 changed=9 page_sha256=f23bc80a0741031aaba10720e553924cc39e0c973deac292a30cc3e11171348b answers_sha256=bceecdf0921c6042aaaa3ab658b7414ce90c0b598e69f38a15c6a88ebdb572fb unknown_commands=0
2026-12-03 15:09:06 UTC  DONE  all conditions hold
```
