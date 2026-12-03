# How the run worked: Q45_08_45_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_08_45_051

Page: cote 45, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 20:51:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:37:22 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=21
2026-12-03 20:37:53 UTC  CROP  P02 P02_c01.jpg scan_box=797,328,915,401 size=700x433
2026-12-03 20:37:53 UTC  CROP  P04 P04_c01.jpg scan_box=783,460,920,573 size=700x577 on=G02
2026-12-03 20:37:53 UTC  CROP  P05 P05_c01.jpg scan_box=395,569,631,652 size=700x246 on=G02
2026-12-03 20:37:53 UTC  CROP  P06 P06_c01.jpg scan_box=1325,739,1655,807 size=700x144
2026-12-03 20:37:53 UTC  CROP  P07 P07_c01.jpg scan_box=1070,983,1263,1059 size=700x276
2026-12-03 20:37:53 UTC  CROP  P08 P08_c01.jpg scan_box=928,1168,1091,1241 size=700x313
2026-12-03 20:37:53 UTC  CROP  P09 P09_c01.jpg scan_box=455,1415,777,1487 size=700x157
2026-12-03 20:37:53 UTC  CROP  P11 P11_c01.jpg scan_box=463,1536,1564,1596 size=700x38
2026-12-03 20:37:53 UTC  CROP  P12 P12_c01.jpg scan_box=560,1578,904,1640 size=700x126
2026-12-03 20:37:53 UTC  CROP  P13 P13_c01.jpg scan_box=1441,1639,1599,1716 size=700x341
2026-12-03 20:37:54 UTC  CROP  P14 P14_c01.jpg scan_box=806,1792,1012,1872 size=700x272
2026-12-03 20:37:54 UTC  CROP  P15 P15_c01.jpg scan_box=531,1857,648,1931 size=700x443
2026-12-03 20:37:54 UTC  CROP  P16 P16_c01.jpg scan_box=959,1852,1354,1922 size=700x124
2026-12-03 20:37:54 UTC  CROP  P17 P17_c01.jpg scan_box=1486,1850,1651,1937 size=700x369
2026-12-03 20:37:54 UTC  CROP  P19 P19_c01.jpg scan_box=1489,1924,1662,1998 size=700x299
2026-12-03 20:37:54 UTC  CROP  P19 P19_c02.jpg scan_box=538,1984,774,2076 size=700x273
2026-12-03 20:37:54 UTC  CROP  P20 P20_c01.jpg scan_box=782,1981,1110,2072 size=700x194
2026-12-03 20:37:54 UTC  CROP  P21 P21_c01.jpg scan_box=1190,1976,1487,2079 size=700x243
2026-12-03 20:37:54 UTC  CROP  P22 P22_c01.jpg scan_box=34,149,325,432 size=700x681 on=page.jpg
2026-12-03 20:37:54 UTC  CROP  P23 P23_c01.jpg scan_box=19,374,344,852 size=476x700 on=page.jpg
2026-12-03 20:37:54 UTC  CROP  P24 P24_c01.jpg scan_box=1096,787,1667,912 size=700x153 on=G04
2026-12-03 20:37:55 UTC  CROP  P24 P24_c02.jpg scan_box=1104,888,1679,1014 size=700x153 on=G04
2026-12-03 20:37:55 UTC  CROP  P26 P26_c01.jpg scan_box=26,1746,520,2137 size=700x554 on=page.jpg
2026-12-03 20:39:32 UTC  CROP  P11 P11_c02.jpg scan_box=954,1299,1531,1373 size=700x90
2026-12-03 20:39:32 UTC  CROP-REFUSED  P26 used=24 cap=24
2026-12-03 20:39:32 UTC  CROP-REFUSED  P24 used=24 cap=24
2026-12-03 20:39:57 UTC  READINGS  places=21 letters=39 seen_sha256=2f44b87f8fe135b23cd616d43516f1f3f8c30b11b91150720521229e32ec67f7
2026-12-03 20:40:54 UTC  APPLY-STOPPED  row P19: the stretch of our text this place replaces ('$ trivial \inserted{[i.e. $\rho=0$]}, par le lemme de \unsure{Bru---}]
2026-12-03 20:41:06 UTC  APPLY-STOPPED  rows P19 and P20 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:41:22 UTC  APPLY  places=21 changed=7 page_sha256=8043b5e8862b7a676cebae08ac5b3f173888a0503159a6f28c32bcebcec31bc7 answers_sha256=dbc3c134951a9a768552848a8651d3691064adb99e69f0815e9bb645c3c380f7 unknown_commands=0
2026-12-03 20:41:22 UTC  DONE  all conditions hold
2026-12-03 20:51:50 UTC  DONE  all conditions hold
```
