# How the run worked: Q156x8_20_156-8_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_20_156-8_100

Page: cote 156-8, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:29:18 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=12
2026-12-03 12:30:27 UTC  CROP  P01 P01_c01.jpg scan_box=538,385,733,463 size=700x280
2026-12-03 12:30:28 UTC  CROP  P02 P02_c01.jpg scan_box=1172,372,1373,474 size=700x355
2026-12-03 12:30:28 UTC  CROP  P03 P03_c01.jpg scan_box=1427,500,1643,590 size=700x292
2026-12-03 12:30:28 UTC  CROP  P05 P05_c01.jpg scan_box=244,939,1167,1050 size=700x84
2026-12-03 12:30:29 UTC  CROP  P06 P06_c01.jpg scan_box=1256,930,1548,995 size=700x156
2026-12-03 12:30:29 UTC  CROP  P07 P07_c01.jpg scan_box=453,1121,605,1191 size=700x322
2026-12-03 12:30:30 UTC  CROP  P08 P08_c01.jpg scan_box=1430,1359,1626,1424 size=700x232
2026-12-03 12:30:30 UTC  CROP  P09 P09_c01.jpg scan_box=715,1370,1259,1480 size=700x142
2026-12-03 12:30:30 UTC  CROP  P12 P12_c01.jpg scan_box=674,1910,751,2026 size=465x700
2026-12-03 12:30:31 UTC  CROP  P12 P12_c02.jpg scan_box=859,1929,1021,2024 size=700x410
2026-12-03 12:30:31 UTC  CROP  P13 P13_c01.jpg scan_box=11,529,299,1131 size=335x700 on=page.jpg
2026-12-03 12:30:31 UTC  CROP  P13 P13_c02.jpg scan_box=11,3,307,582 size=358x700 on=page.jpg
2026-12-03 12:30:32 UTC  CROP  P14 P14_c01.jpg scan_box=111,1099,259,1426 size=317x700 on=page.jpg
2026-12-03 12:30:32 UTC  CROP  P15 P15_c01.jpg scan_box=111,1143,255,1800 size=153x700 on=page.jpg
2026-12-03 12:30:33 UTC  CROP  P16 P16_c01.jpg scan_box=37,2068,503,2317 size=700x374
2026-12-03 12:31:55 UTC  CROP  P16 P16_c02.jpg scan_box=322,2093,461,2227 size=700x675
2026-12-03 12:32:29 UTC  READINGS  places=13 letters=24 seen_sha256=5d80f98e72a2b8423201df44f2f59859f5a5fcd0d329598e4c6468154e6818bf
2026-12-03 12:35:11 UTC  APPLY  places=13 changed=6 page_sha256=d88a4fed729044607ec11101f919adaa04797f0d4909061f957ecfd84d36dc52 answers_sha256=8809b37be72cfa0d762444f5cf7941039dd6019235370df7ba3f35176c2d9944 unknown_commands=0
2026-12-03 12:35:11 UTC  DONE  all conditions hold
```
