# How the run worked: Q29_12_29_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_12_29_072

Page: cote 29, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:58 UTC  PLACES  places=11 pictures=5 his=3 placed_by_map=14
2026-12-03 15:43:04 UTC  CROP  P04 P04_c01.jpg scan_box=1176,350,1278,434 size=700x576
2026-12-03 15:43:04 UTC  CROP  P05 P05_c01.jpg scan_box=611,548,808,654 size=700x377
2026-12-03 15:43:05 UTC  CROP  P05 P05_c02.jpg scan_box=798,550,1001,656 size=700x366
2026-12-03 15:43:05 UTC  CROP  P06 P06_c01.jpg scan_box=1042,557,1150,649 size=700x596
2026-12-03 15:43:05 UTC  CROP  P08 P08_c01.jpg scan_box=874,763,1079,846 size=700x283
2026-12-03 15:43:06 UTC  CROP  P10 P10_c01.jpg scan_box=815,1347,1057,1420 size=700x211
2026-12-03 15:43:06 UTC  CROP  P11 P11_c01.jpg scan_box=873,1419,1084,1496 size=700x255
2026-12-03 15:43:06 UTC  CROP  P12 P12_c01.jpg scan_box=598,1571,909,1677 size=700x239
2026-12-03 15:43:06 UTC  CROP  P12 P12_c02.jpg scan_box=902,1585,1149,1681 size=700x272
2026-12-03 15:43:07 UTC  CROP  P13 P13_c01.jpg scan_box=567,1686,692,1794 size=700x605
2026-12-03 15:43:07 UTC  CROP  P13 P13_c02.jpg scan_box=826,1695,981,1799 size=700x470
2026-12-03 15:43:07 UTC  CROP  P15 P15_c01.jpg scan_box=21,439,228,568 size=700x436 on=G01
2026-12-03 15:43:07 UTC  CROP  P16 P16_c01.jpg scan_box=17,519,256,718 size=700x583 on=G01
2026-12-03 15:43:08 UTC  CROP  P17 P17_c01.jpg scan_box=59,722,299,827 size=700x306 on=G02
2026-12-03 15:44:34 UTC  CROP  X01 X01_c01.jpg scan_box=333,1820,941,1935 size=700x132 on=page.jpg
2026-12-03 15:44:34 UTC  CROP  X01 X01_c02.jpg scan_box=918,1812,1556,1965 size=700x168 on=page.jpg
2026-12-03 15:44:35 UTC  READINGS  places=11 letters=22 seen_sha256=f78ed96ad70a4430ae56c4a90f9f69ffffe7425c563f1231b2f69e2928ff6e00
2026-12-03 15:47:46 UTC  APPLY  places=11 changed=5 page_sha256=8664b484d2bcd0a2d02c8786b81bb24d0dd0b82aeccd905bcf9fb5da09f92135 answers_sha256=f6280518006f8791fd7d8605dcdce24df385396a63fe265dfdcda9a6dcd2b3cc unknown_commands=0
2026-12-03 15:47:46 UTC  DONE  all conditions hold
2026-12-03 15:48:19 UTC  DONE  all conditions hold
```
