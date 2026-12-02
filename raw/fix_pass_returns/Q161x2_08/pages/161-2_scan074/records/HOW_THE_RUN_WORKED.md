# How the run worked: Q161x2_08_161-2_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_08_161-2_074

Page: cote 161-2, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:29 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=29
2026-12-02 08:18:23 UTC  CROP  P01 P01_c01.jpg scan_box=164,188,253,237 size=700x385
2026-12-02 08:18:23 UTC  CROP  P02 P02_c01.jpg scan_box=292,106,575,257 size=700x373
2026-12-02 08:18:23 UTC  CROP  P02 P02_c02.jpg scan_box=602,108,778,241 size=700x529
2026-12-02 08:18:23 UTC  CROP  P04 P04_c01.jpg scan_box=500,324,690,370 size=700x169
2026-12-02 08:18:23 UTC  CROP  P05 P05_c01.jpg scan_box=1295,320,1364,386 size=700x670
2026-12-02 08:18:23 UTC  CROP  P06 P06_c01.jpg scan_box=242,357,721,437 size=700x117
2026-12-02 08:18:24 UTC  CROP  P07 P07_c01.jpg scan_box=518,438,587,506 size=700x690
2026-12-02 08:18:24 UTC  CROP  P08 P08_c01.jpg scan_box=739,429,1230,509 size=700x114
2026-12-02 08:18:24 UTC  CROP  P09 P09_c01.jpg scan_box=1073,519,1185,588 size=700x431
2026-12-02 08:18:24 UTC  CROP  P10 P10_c01.jpg scan_box=668,590,865,640 size=700x178
2026-12-02 08:18:24 UTC  CROP  P11 P11_c01.jpg scan_box=485,623,688,720 size=700x334
2026-12-02 08:18:24 UTC  CROP  P12 P12_c01.jpg scan_box=1400,661,1450,735 size=473x700
2026-12-02 08:18:24 UTC  CROP  P13 P13_c01.jpg scan_box=1456,655,1620,735 size=700x341
2026-12-02 08:18:25 UTC  CROP  P15 P15_c01.jpg scan_box=717,815,1266,935 size=700x153
2026-12-02 08:18:25 UTC  CROP  P16 P16_c01.jpg scan_box=1063,860,1177,930 size=700x430
2026-12-02 08:18:25 UTC  CROP  P17 P17_c01.jpg scan_box=221,936,323,978 size=700x288
2026-12-02 08:18:25 UTC  CROP  P19 P19_c01.jpg scan_box=1097,1079,1164,1121 size=700x439
2026-12-02 08:18:25 UTC  CROP  P20 P20_c01.jpg scan_box=1423,1067,1701,1138 size=700x179
2026-12-02 08:18:25 UTC  CROP  P22 P22_c01.jpg scan_box=296,1211,357,1277 size=647x700
2026-12-02 08:18:26 UTC  CROP  P23 P23_c01.jpg scan_box=1162,1385,1307,1459 size=700x357
2026-12-02 08:18:26 UTC  CROP  P24 P24_c01.jpg scan_box=1217,1422,1315,1480 size=700x414
2026-12-02 08:18:26 UTC  CROP  P26 P26_c01.jpg scan_box=277,1487,348,1536 size=700x483
2026-12-02 08:18:26 UTC  CROP  P27 P27_c01.jpg scan_box=809,1561,909,1617 size=700x392
2026-12-02 08:18:26 UTC  CROP  P28 P28_c01.jpg scan_box=1160,1564,1375,1604 size=700x130
2026-12-02 08:18:26 UTC  CROP  P29 P29_c01.jpg scan_box=440,1661,940,1760 size=700x139
2026-12-02 08:19:35 UTC  CROP  P26 P26_c02.jpg scan_box=1182,1483,1283,1536 size=700x367
2026-12-02 08:20:31 UTC  READINGS  places=24 letters=47 seen_sha256=c4882e6e92b9418ef5937b2aefffeab3f18cefa84ffafbf7d1a5b9188f777e57
2026-12-02 08:23:23 UTC  APPLY  places=24 changed=7 page_sha256=bea8adf51cb6b976225c7f7511d1a8a72ce8c69cb4981c35d12429c37094b5b3 answers_sha256=4f88e31368a1dd5d8354aac2fa53aae57f278171cdfe3f668334f69390fd3fc6 unknown_commands=0
2026-12-02 08:23:23 UTC  DONE  all conditions hold
2026-12-02 09:00:31 UTC  DONE  all conditions hold
```
