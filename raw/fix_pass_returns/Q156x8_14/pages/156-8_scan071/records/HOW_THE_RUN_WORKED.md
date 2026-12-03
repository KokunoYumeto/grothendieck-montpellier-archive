# How the run worked: Q156x8_14_156-8_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_14_156-8_071

Page: cote 156-8, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:54 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=21
2026-12-03 11:54:35 UTC  CROP  P01 P01_c01.jpg scan_box=1080,66,1358,169 size=700x259
2026-12-03 11:54:35 UTC  CROP  P02 P02_c01.jpg scan_box=453,174,695,263 size=700x257
2026-12-03 11:54:35 UTC  CROP  P03 P03_c01.jpg scan_box=771,278,917,372 size=700x451
2026-12-03 11:54:35 UTC  CROP  P04 P04_c01.jpg scan_box=1005,293,1109,365 size=700x485
2026-12-03 11:54:36 UTC  CROP  P05 P05_c01.jpg scan_box=497,479,820,597 size=700x256
2026-12-03 11:54:36 UTC  CROP  P08 P08_c01.jpg scan_box=429,727,714,817 size=700x221
2026-12-03 11:54:36 UTC  CROP  P09 P09_c01.jpg scan_box=341,815,824,928 size=700x164
2026-12-03 11:54:36 UTC  CROP  P10 P10_c01.jpg scan_box=1300,875,1670,1012 size=700x259
2026-12-03 11:54:36 UTC  CROP  P12 P12_c01.jpg scan_box=1416,985,1592,1188 size=607x700
2026-12-03 11:54:36 UTC  CROP  P14 P14_c01.jpg scan_box=341,1610,867,1752 size=700x189
2026-12-03 11:54:36 UTC  CROP  P15 P15_c01.jpg scan_box=340,1703,814,1824 size=700x179
2026-12-03 11:54:37 UTC  CROP  P16 P16_c01.jpg scan_box=351,1812,1002,1943 size=700x141
2026-12-03 11:54:37 UTC  CROP  P18 P18_c01.jpg scan_box=864,1977,990,2083 size=700x589
2026-12-03 11:54:37 UTC  CROP  P21 P21_c01.jpg scan_box=1096,2125,1477,2235 size=700x202
2026-12-03 11:54:37 UTC  CROP  P22 P22_c01.jpg scan_box=23,738,575,1409 size=576x700 on=page.jpg
2026-12-03 11:54:37 UTC  CROP  P22 P22_c02.jpg scan_box=266,1081,498,1371 size=560x700
2026-12-03 11:54:37 UTC  CROP  P23 P23_c01.jpg scan_box=15,1668,623,2323 size=650x700 on=page.jpg
2026-12-03 11:54:37 UTC  CROP  P23 P23_c02.jpg scan_box=463,1361,1078,1872 size=700x582 on=page.jpg
2026-12-03 11:56:08 UTC  READINGS  places=19 letters=35 seen_sha256=14feddd355034a5f5b7f5e408eced02fac138c7560b35698058a94c231086368
2026-12-03 11:57:54 UTC  CROP  P10 P10_c02.jpg scan_box=324,922,702,1060 size=700x256
2026-12-03 11:57:54 UTC  CROP  P22 P22_c03.jpg scan_box=353,895,534,1102 size=612x700
2026-12-03 11:57:54 UTC  CROP  P23 P23_c03.jpg scan_box=379,1544,707,1848 size=700x649 on=page.jpg
2026-12-03 11:57:54 UTC  CROP  P23 P23_c04.jpg scan_box=582,1420,914,1704 size=700x599 on=page.jpg
2026-12-03 12:01:02 UTC  APPLY  places=19 changed=13 page_sha256=d24ee04d6303ed83397b15f8457d5f9d6b09a095dcdfb2ab347947d4cad2372d answers_sha256=b739fa12367288653698ca94f4014a928274d2cd682f8c883206fd9f620a21ec unknown_commands=0
2026-12-03 12:01:02 UTC  DONE  all conditions hold
```
