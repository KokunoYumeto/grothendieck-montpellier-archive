# How the run worked: Q149s_03_149_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_03_149_053

Page: cote 149, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:58 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-02 15:58:48 UTC  CROP  P02 P02_c01.jpg scan_box=733,150,1287,253 size=700x130
2026-12-02 15:58:48 UTC  CROP  P02 P02_c02.jpg scan_box=1279,130,1663,264 size=700x244
2026-12-02 15:58:48 UTC  CROP  P03 P03_c01.jpg scan_box=1222,248,1548,356 size=700x232
2026-12-02 15:58:48 UTC  CROP  P04 P04_c01.jpg scan_box=483,521,624,598 size=700x382
2026-12-02 15:58:48 UTC  CROP  P05 P05_c01.jpg scan_box=632,704,959,821 size=700x250
2026-12-02 15:58:49 UTC  CROP  P06 P06_c01.jpg scan_box=1157,694,1295,803 size=700x553
2026-12-02 15:58:49 UTC  CROP  P07 P07_c01.jpg scan_box=1019,814,1148,927 size=700x613
2026-12-02 15:58:49 UTC  CROP  P08 P08_c01.jpg scan_box=890,979,1647,1070 size=700x84
2026-12-02 15:58:49 UTC  CROP  P09 P09_c01.jpg scan_box=512,1129,1573,1277 size=700x98
2026-12-02 15:58:49 UTC  CROP  P11 P11_c01.jpg scan_box=1063,1401,1189,1483 size=700x456
2026-12-02 15:58:50 UTC  CROP  P12 P12_c01.jpg scan_box=705,1487,802,1533 size=700x332
2026-12-02 15:58:50 UTC  CROP  P13 P13_c01.jpg scan_box=1180,1468,1299,1557 size=700x524
2026-12-02 15:58:50 UTC  CROP  P14 P14_c01.jpg scan_box=1383,1465,1507,1562 size=700x548
2026-12-02 16:00:25 UTC  CROP  P16 P16_c01.jpg scan_box=953,1860,1617,1980 size=700x127
2026-12-02 16:00:25 UTC  CROP  P17 P17_c01.jpg scan_box=983,1964,1504,2057 size=700x125
2026-12-02 16:00:25 UTC  CROP  P18 P18_c01.jpg scan_box=282,2105,717,2189 size=700x135
2026-12-02 16:00:25 UTC  CROP  P19 P19_c01.jpg scan_box=957,2056,1381,2155 size=700x163
2026-12-02 16:00:26 UTC  CROP  P23 P23_c01.jpg scan_box=11,1193,176,1736 size=213x700 on=page.jpg
2026-12-02 16:00:26 UTC  CROP  P23 P23_c02.jpg scan_box=23,774,204,1237 size=274x700 on=page.jpg
2026-12-02 16:00:26 UTC  CROP  P09 P09_c02.jpg scan_box=1199,1132,1588,1231 size=700x178
2026-12-02 16:02:23 UTC  READINGS  places=18 letters=27 seen_sha256=332d68f816baa9789831003793502b52935804fb99ff75ecc0682e1c0a5c168d
2026-12-02 16:06:12 UTC  CROP  X01 X01_c01.jpg scan_box=713,616,823,685 size=700x439 on=G02
2026-12-02 16:06:12 UTC  CROP  X02 X02_c01.jpg scan_box=223,361,409,524 size=700x613 on=M01
2026-12-02 16:26:45 UTC  APPLY  places=18 changed=14 page_sha256=dd1913640e93245aac5bdf52eed419ab8afae7d1b852cd06f51401b34d326ea0 answers_sha256=d7413a360135ddab7bfa41256211d2d57aba462cef7116498b87d3a7fc7453c1 unknown_commands=0
2026-12-02 16:26:45 UTC  DONE  all conditions hold
2026-12-02 16:28:49 UTC  DONE  all conditions hold
```
