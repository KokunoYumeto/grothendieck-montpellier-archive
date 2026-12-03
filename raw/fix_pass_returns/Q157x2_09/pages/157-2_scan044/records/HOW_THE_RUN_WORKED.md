# How the run worked: Q157x2_09_157-2_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_09_157-2_044

Page: cote 157-2, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X03 (none (G01 x1.00)).

## The log

```
2026-12-03 15:29:55 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=31
2026-12-03 15:30:54 UTC  CROP  P01 P01_c01.jpg scan_box=446,69,875,137 size=700x111
2026-12-03 15:30:55 UTC  CROP  P05 P05_c01.jpg scan_box=545,307,735,394 size=700x321
2026-12-03 15:30:55 UTC  CROP  P06 P06_c01.jpg scan_box=366,691,457,771 size=700x615
2026-12-03 15:30:55 UTC  CROP  P08 P08_c01.jpg scan_box=829,666,900,734 size=700x670
2026-12-03 15:30:55 UTC  CROP  P09 P09_c01.jpg scan_box=895,648,1089,735 size=700x314
2026-12-03 15:30:56 UTC  CROP  P10 P10_c01.jpg scan_box=234,768,652,864 size=700x161
2026-12-03 15:30:56 UTC  CROP  P11 P11_c01.jpg scan_box=777,753,909,820 size=700x355
2026-12-03 15:30:56 UTC  CROP  P12 P12_c01.jpg scan_box=1304,690,1650,792 size=700x206
2026-12-03 15:30:56 UTC  CROP  P13 P13_c01.jpg scan_box=239,884,502,961 size=700x205
2026-12-03 15:30:56 UTC  CROP  P14 P14_c01.jpg scan_box=1161,802,1396,886 size=700x250
2026-12-03 15:30:57 UTC  CROP  P15 P15_c01.jpg scan_box=1428,779,1597,868 size=700x369
2026-12-03 15:30:57 UTC  CROP  P16 P16_c01.jpg scan_box=563,929,788,1023 size=700x292
2026-12-03 15:30:57 UTC  CROP  P17 P17_c01.jpg scan_box=969,905,1086,992 size=700x521
2026-12-03 15:30:57 UTC  CROP  P22 P22_c01.jpg scan_box=341,1517,689,1608 size=700x183
2026-12-03 15:30:58 UTC  CROP  P24 P24_c01.jpg scan_box=1391,1551,1528,1627 size=700x388
2026-12-03 15:30:58 UTC  CROP  P26 P26_c01.jpg scan_box=1053,2032,1291,2141 size=700x321
2026-12-03 15:30:58 UTC  CROP  P29 P29_c01.jpg scan_box=430,2246,580,2324 size=700x364
2026-12-03 15:30:58 UTC  CROP  P30 P30_c01.jpg scan_box=614,2219,800,2298 size=700x297
2026-12-03 15:32:57 UTC  READINGS  places=18 letters=18 seen_sha256=bd28820a3bcb4e31bbe8dfcf18fbf6cb0b81f6006e04d005b05057bbcfdd0bcf
2026-12-03 15:34:45 UTC  CROP  P03 P03_c01.jpg scan_box=174,193,371,313 size=700x426
2026-12-03 15:34:45 UTC  CROP  X01 X01_c01.jpg scan_box=887,678,982,735 size=700x420 on=G02
2026-12-03 15:34:46 UTC  CROP  X02 X02_c01.jpg scan_box=1486,980,1582,1046 size=700x481 on=G02
2026-12-03 15:37:05 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:37:41 UTC  APPLY  places=18 changed=19 page_sha256=28093c64b63f1b12e7537148316b639a282adaa90064f787bf3b562b402a27a6 answers_sha256=ab430d8dde22e5b7d34e7113b11a41f2a247a53928f0c35b540e93aaea72fcba unknown_commands=0
2026-12-03 15:37:41 UTC  DONE  all conditions hold
2026-12-03 15:56:28 UTC  DONE  all conditions hold
```
