# How the run worked: Q137_07_137_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_07_137_029

Page: cote 137, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: P06 (none (G01 x1.00)).

## The log

```
2026-12-03 15:29:25 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:31:02 UTC  CROP  P01 P01_c01.jpg scan_box=245,200,333,243 size=700x342
2026-12-03 15:31:02 UTC  CROP  P02 P02_c01.jpg scan_box=1062,277,1178,349 size=700x434
2026-12-03 15:31:03 UTC  CROP  P02 P02_c02.jpg scan_box=488,276,926,408 size=700x211
2026-12-03 15:31:03 UTC  CROP  P03 P03_c01.jpg scan_box=350,365,653,442 size=700x178
2026-12-03 15:31:03 UTC  CROP  P04 P04_c01.jpg scan_box=955,353,1042,428 size=700x603
2026-12-03 15:31:04 UTC  CROP  P05 P05_c01.jpg scan_box=260,423,557,529 size=700x250
2026-12-03 15:31:04 UTC  CROP  P07 P07_c01.jpg scan_box=909,512,1233,643 size=700x283
2026-12-03 15:31:04 UTC  CROP  P08 P08_c01.jpg scan_box=714,680,1132,773 size=700x156
2026-12-03 15:31:05 UTC  CROP  P09 P09_c01.jpg scan_box=1243,726,1351,796 size=700x454
2026-12-03 15:31:05 UTC  CROP  P10 P10_c01.jpg scan_box=676,880,1055,1017 size=700x253
2026-12-03 15:31:05 UTC  CROP  P10 P10_c02.jpg scan_box=465,922,796,1199 size=700x586
2026-12-03 15:31:05 UTC  CROP  P10 P10_c03.jpg scan_box=875,1002,1232,1223 size=700x433 on=page.jpg
2026-12-03 15:31:06 UTC  CROP  P13 P13_c01.jpg scan_box=1160,1455,1392,1543 size=700x266
2026-12-03 15:31:06 UTC  CROP  P14 P14_c01.jpg scan_box=1051,1550,1283,1652 size=700x308
2026-12-03 15:31:06 UTC  CROP  P15 P15_c01.jpg scan_box=853,1752,1100,1838 size=700x244
2026-12-03 15:31:07 UTC  CROP  P17 P17_c01.jpg scan_box=684,1853,795,1943 size=700x568
2026-12-03 15:31:07 UTC  CROP  P22 P22_c01.jpg scan_box=66,1054,390,1311 size=700x555 on=page.jpg
2026-12-03 15:32:50 UTC  READINGS  places=14 letters=27 seen_sha256=d60207c38074bf74261f272cd24a7ccca4b0ebc5f942f0f4cfb7a08ecbf0afa4
2026-12-03 15:34:15 UTC  CROP  X01 X01_c01.jpg scan_box=1178,445,1377,519 size=700x260 on=G01
2026-12-03 15:35:26 UTC  APPLY  places=14 changed=6 page_sha256=573d08290f674714bee5bfc7330f904bd8f86ad1051be4064d60c0ae46604977 answers_sha256=d97ffe9665faf9b9b92ce0225f9c3f33f3d71b1c65bb34cb1338ff39fbf5237b unknown_commands=0
2026-12-03 15:35:27 UTC  DONE  all conditions hold
```
