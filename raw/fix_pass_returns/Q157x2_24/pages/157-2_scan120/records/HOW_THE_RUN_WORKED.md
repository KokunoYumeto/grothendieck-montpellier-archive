# How the run worked: Q157x2_24_157-2_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_24_157-2_120

Page: cote 157-2, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:31 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=12
2026-12-03 15:54:09 UTC  CROP  P02 P02_c01.jpg scan_box=1097,307,1188,367 size=700x462 on=G02
2026-12-03 15:54:10 UTC  CROP  P03 P03_c01.jpg scan_box=1364,571,1455,672 size=631x700 on=G03
2026-12-03 15:54:10 UTC  CROP  P04 P04_c01.jpg scan_box=463,752,597,826 size=700x387 on=G03
2026-12-03 15:54:10 UTC  CROP  P05 P05_c01.jpg scan_box=675,710,1007,801 size=700x192 on=G03
2026-12-03 15:54:10 UTC  CROP  P06 P06_c01.jpg scan_box=378,841,469,950 size=584x700 on=G04
2026-12-03 15:54:11 UTC  CROP  P06 P06_c02.jpg scan_box=718,815,1003,931 size=700x285 on=G04
2026-12-03 15:54:11 UTC  CROP  P06 P06_c03.jpg scan_box=485,953,724,1052 size=700x290 on=G04
2026-12-03 15:54:11 UTC  CROP  P07 P07_c01.jpg scan_box=798,1197,999,1290 size=700x324 on=G04
2026-12-03 15:54:11 UTC  CROP  P07 P07_c02.jpg scan_box=238,1268,323,1366 size=607x700 on=G04
2026-12-03 15:54:12 UTC  CROP  P09 P09_c01.jpg scan_box=523,1599,712,1683 size=700x311 on=G05
2026-12-03 15:54:12 UTC  CROP  P10 P10_c01.jpg scan_box=561,1788,953,1996 size=700x371 on=G06
2026-12-03 15:54:12 UTC  CROP  P10 P10_c02.jpg scan_box=944,1730,1318,1947 size=700x406 on=G06
2026-12-03 15:54:12 UTC  CROP  P11 P11_c01.jpg scan_box=585,2091,809,2196 size=700x328 on=G06
2026-12-03 15:54:12 UTC  CROP  P12 P12_c01.jpg scan_box=668,2158,1078,2320 size=700x277 on=G06
2026-12-03 15:54:12 UTC  CROP  P13 P13_c01.jpg scan_box=66,1796,349,2079 size=700x700 on=M01
2026-12-03 15:54:13 UTC  CROP  P13 P13_c02.jpg scan_box=115,1909,516,2214 size=700x532 on=M01
2026-12-03 15:57:07 UTC  READINGS  places=11 letters=11 seen_sha256=01812d2a5b317fe689e55bab958e786a9700f946f7adfc37f426b91e2bf2a15a
2026-12-03 16:00:33 UTC  APPLY  places=11 changed=7 page_sha256=54b3f68fd95e5fb426be6690488d8c1481f37f2a919b3a208b34cc62d31de46a answers_sha256=f39607726098d5e2c4219302e199ab42de6ae027d265bf5cc77fcf050d1e7c28 unknown_commands=1
2026-12-03 16:00:33 UTC  DONE  all conditions hold
2026-12-03 16:00:50 UTC  APPLY  places=11 changed=7 page_sha256=51e90187658c04f20271e61124e4fb345db730b38c68769930e615566b003aa2 answers_sha256=11b5fda7d73ab4bb9f1a6b2d2a79b194c8de21813023c424cb564fcbdc4ca3ff unknown_commands=0
2026-12-03 16:00:50 UTC  DONE  all conditions hold
```
