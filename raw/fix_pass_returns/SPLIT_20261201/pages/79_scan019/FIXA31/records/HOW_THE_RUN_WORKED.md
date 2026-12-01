# How the run worked: FIXA31_79_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA31_79_019

Page: cote 79, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:54 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-01 15:18:15 UTC  CROP  P01 P01_c01.jpg scan_box=817,61,1049,198 size=700x413
2026-12-01 15:18:15 UTC  CROP  P02 P02_c01.jpg scan_box=1423,66,1613,196 size=700x479
2026-12-01 15:18:15 UTC  CROP  P03 P03_c01.jpg scan_box=504,314,714,430 size=700x387
2026-12-01 15:18:15 UTC  CROP  P03 P03_c02.jpg scan_box=745,302,1048,411 size=700x252
2026-12-01 15:18:15 UTC  CROP  P04 P04_c01.jpg scan_box=1099,428,1206,507 size=700x517
2026-12-01 15:18:15 UTC  CROP  P05 P05_c01.jpg scan_box=621,545,845,661 size=700x362
2026-12-01 15:18:15 UTC  CROP  P05 P05_c02.jpg scan_box=984,522,1311,628 size=700x227
2026-12-01 15:18:15 UTC  CROP  P11 P11_c01.jpg scan_box=1421,1036,1512,1171 size=472x700
2026-12-01 15:18:15 UTC  CROP  P12 P12_c01.jpg scan_box=277,1307,428,1398 size=700x422
2026-12-01 15:18:15 UTC  CROP  P13 P13_c01.jpg scan_box=272,1566,606,1683 size=700x245
2026-12-01 15:18:15 UTC  CROP  P14 P14_c01.jpg scan_box=1031,1527,1180,1615 size=700x413
2026-12-01 15:18:15 UTC  CROP  P15 P15_c01.jpg scan_box=267,1772,688,1939 size=700x278
2026-12-01 15:18:15 UTC  CROP  P15 P15_c02.jpg scan_box=676,1735,958,1879 size=700x357
2026-12-01 15:18:15 UTC  CROP  P15 P15_c03.jpg scan_box=944,1724,1529,1843 size=700x142
2026-12-01 15:18:15 UTC  CROP  P16 P16_c01.jpg scan_box=542,1997,911,2133 size=700x258
2026-12-01 15:18:15 UTC  CROP  P16 P16_c02.jpg scan_box=912,1977,1182,2089 size=700x290
2026-12-01 15:18:16 UTC  CROP  P16 P16_c03.jpg scan_box=1340,1936,1653,2069 size=700x297
2026-12-01 15:20:48 UTC  READINGS  places=11 letters=16 seen_sha256=316c748be664b869eca8662dd6e6c2819e128069c1465b8825f28c574e259a5c
2026-12-01 15:21:24 UTC  CROP  P16 P16_c04.jpg scan_box=769,2007,906,2089 size=700x419 on=G04
2026-12-01 15:22:08 UTC  APPLY  places=11 changed=4 page_sha256=3f7ddc4ac941e22adcec11d6fd82f61e0759ee2163fdcf39b9fe724e7a91ee19 answers_sha256=830a010578757d7bbd3cd6cc49bd6c7aef9622fe44475f69bfc279ffb46b6971 unknown_commands=0
2026-12-01 15:22:09 UTC  DONE  all conditions hold
2026-12-01 15:33:43 UTC  DONE  all conditions hold
```
