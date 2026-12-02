# How the run worked: Q33_01_33_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_01_33_024

Page: cote 33, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:01 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 11:52:39 UTC  CROP  P02 P02_c01.jpg scan_box=530,282,746,394 size=700x363
2026-12-02 11:52:39 UTC  CROP  P02 P02_c02.jpg scan_box=971,262,1172,402 size=700x488
2026-12-02 11:52:39 UTC  CROP  P02 P02_c03.jpg scan_box=1337,262,1641,384 size=700x281
2026-12-02 11:52:39 UTC  CROP  P03 P03_c01.jpg scan_box=167,548,662,663 size=700x163
2026-12-02 11:52:40 UTC  CROP  P04 P04_c01.jpg scan_box=639,580,916,701 size=700x306
2026-12-02 11:52:40 UTC  CROP  P05 P05_c01.jpg scan_box=226,702,586,772 size=700x136
2026-12-02 11:52:40 UTC  CROP  P06 P06_c01.jpg scan_box=728,674,926,754 size=700x283
2026-12-02 11:52:40 UTC  CROP  P07 P07_c01.jpg scan_box=228,775,457,861 size=700x263
2026-12-02 11:52:40 UTC  CROP  P09 P09_c01.jpg scan_box=918,770,1052,843 size=700x381
2026-12-02 11:52:40 UTC  CROP  P11 P11_c01.jpg scan_box=461,868,598,932 size=700x327
2026-12-02 11:52:41 UTC  CROP  P12 P12_c01.jpg scan_box=977,921,1129,1032 size=700x511
2026-12-02 11:52:41 UTC  CROP  P13 P13_c01.jpg scan_box=1151,934,1263,997 size=700x394
2026-12-02 11:52:41 UTC  CROP  P15 P15_c01.jpg scan_box=430,1043,659,1148 size=700x321
2026-12-02 11:52:41 UTC  CROP  P16 P16_c01.jpg scan_box=1054,990,1427,1106 size=700x218
2026-12-02 11:52:41 UTC  CROP  P17 P17_c01.jpg scan_box=1307,1043,1398,1109 size=700x508
2026-12-02 11:52:41 UTC  CROP  P18 P18_c01.jpg scan_box=960,1131,1363,1221 size=700x156
2026-12-02 11:52:42 UTC  CROP  P20 P20_c01.jpg scan_box=437,1234,600,1351 size=700x502
2026-12-02 11:52:42 UTC  CROP  P22 P22_c01.jpg scan_box=771,1466,931,1604 size=700x604
2026-12-02 11:52:42 UTC  CROP  P22 P22_c02.jpg scan_box=1269,1469,1643,1620 size=700x283
2026-12-02 11:52:42 UTC  CROP  P26 P26_c01.jpg scan_box=673,1917,887,2002 size=700x278
2026-12-02 11:52:42 UTC  CROP  X01 X01_c01.jpg scan_box=1051,653,1135,744 size=646x700 on=G02
2026-12-02 11:52:42 UTC  CROP  X02 X02_c01.jpg scan_box=269,1643,650,1745 size=700x187 on=G04
2026-12-02 11:54:37 UTC  READINGS  places=20 letters=39 seen_sha256=709e0885d5a7bc8b75399c5ad3cfc3749b019119a9b186686473decf6fe6b3da
2026-12-02 11:56:44 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:57:14 UTC  APPLY  places=20 changed=5 page_sha256=44f33ec812dec8b80187aa0178a24dd0d29aced2590c793824bb700ea9a79489 answers_sha256=87b04b620977fc60805edcccc017f1da458fb5aeadfe5d6258854c369d79c865 unknown_commands=0
2026-12-02 11:57:14 UTC  DONE  all conditions hold
2026-12-02 12:05:39 UTC  DONE  all conditions hold
```
