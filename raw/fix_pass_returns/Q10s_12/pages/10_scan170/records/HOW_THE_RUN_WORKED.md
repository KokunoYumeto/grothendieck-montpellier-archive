# How the run worked: Q10s_12_10_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_12_10_170

Page: cote 10, scan 170. Written by tools/done.py from out/progress.log, 2026-12-02 16:38:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:11 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=17
2026-12-02 16:00:45 UTC  CROP  P01 P01_c01.jpg scan_box=530,47,694,108 size=700x260
2026-12-02 16:00:46 UTC  CROP  P02 P02_c01.jpg scan_box=455,205,662,275 size=700x237
2026-12-02 16:00:46 UTC  CROP  P03 P03_c01.jpg scan_box=892,185,1292,267 size=700x144
2026-12-02 16:00:46 UTC  CROP  P04 P04_c01.jpg scan_box=725,286,1071,359 size=700x148
2026-12-02 16:00:46 UTC  CROP  P05 P05_c01.jpg scan_box=1061,353,1355,433 size=700x190
2026-12-02 16:00:46 UTC  CROP  P07 P07_c01.jpg scan_box=732,748,895,851 size=700x442
2026-12-02 16:00:46 UTC  CROP  P09 P09_c01.jpg scan_box=566,1000,686,1078 size=700x455
2026-12-02 16:00:47 UTC  CROP  P10 P10_c01.jpg scan_box=817,940,1369,1050 size=700x139
2026-12-02 16:00:47 UTC  CROP  P11 P11_c01.jpg scan_box=1401,917,1598,1004 size=700x309
2026-12-02 16:00:47 UTC  CROP  P12 P12_c01.jpg scan_box=587,1078,840,1147 size=700x191
2026-12-02 16:00:47 UTC  CROP  P13 P13_c01.jpg scan_box=425,1432,516,1499 size=700x515 on=G05
2026-12-02 16:00:47 UTC  CROP  P14 P14_c01.jpg scan_box=620,1312,1102,1487 size=700x254
2026-12-02 16:00:47 UTC  CROP  P16 P16_c01.jpg scan_box=1346,1659,1414,1773 size=418x700
2026-12-02 16:00:47 UTC  CROP  P18 P18_c01.jpg scan_box=34,2059,153,2159 size=700x588 on=page.jpg
2026-12-02 16:00:48 UTC  CROP  P19 P19_c01.jpg scan_box=148,1670,462,1980 size=700x691 on=page.jpg
2026-12-02 16:02:43 UTC  READINGS  places=15 letters=18 seen_sha256=2abf53813023feb8be78059152cb63c35e8657dccc3962febbd970d40405b464
2026-12-02 16:04:37 UTC  CROP  P03 P03_c02.jpg scan_box=958,195,1049,260 size=700x500
2026-12-02 16:04:37 UTC  CROP  X01 X01_c01.jpg scan_box=1046,1773,1151,1841 size=700x453 on=G05
2026-12-02 16:04:38 UTC  CROP  X02 X02_c01.jpg scan_box=1218,1612,1326,1698 size=700x557 on=G05
2026-12-02 16:23:42 UTC  APPLY  places=15 changed=12 page_sha256=c6948d5de053cef5f19c4ec739e5adb9c532c9b0eb77af6fa2b620e3fe3e75fe answers_sha256=82926a1c648ddc2e5f4409f7a70eb3643a25d21495512d5c5f7f336e18cfb69b unknown_commands=0
2026-12-02 16:23:42 UTC  DONE  all conditions hold
2026-12-02 16:38:12 UTC  DONE  all conditions hold
```
