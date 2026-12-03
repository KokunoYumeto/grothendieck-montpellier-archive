# How the run worked: Q156x9_16_156-9_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_16_156-9_077

Page: cote 156-9, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:35 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-03 11:47:33 UTC  CROP  P03 P03_c01.jpg scan_box=1050,106,1185,217 size=700x576
2026-12-03 11:47:33 UTC  CROP  P04 P04_c01.jpg scan_box=398,222,508,340 size=653x700
2026-12-03 11:47:33 UTC  CROP  P05 P05_c01.jpg scan_box=1346,224,1607,339 size=700x308
2026-12-03 11:47:33 UTC  CROP  P06 P06_c01.jpg scan_box=1357,318,1652,396 size=700x185
2026-12-03 11:47:33 UTC  CROP  P07 P07_c01.jpg scan_box=449,404,767,497 size=700x205
2026-12-03 11:47:33 UTC  CROP  P08 P08_c01.jpg scan_box=1489,385,1601,493 size=700x675
2026-12-03 11:47:34 UTC  CROP  P09 P09_c01.jpg scan_box=1228,481,1571,586 size=700x214
2026-12-03 11:47:34 UTC  CROP  P10 P10_c01.jpg scan_box=574,683,1054,826 size=700x209
2026-12-03 11:47:34 UTC  CROP  P10 P10_c02.jpg scan_box=1228,675,1662,796 size=700x195
2026-12-03 11:47:34 UTC  CROP  P12 P12_c01.jpg scan_box=274,846,789,954 size=700x147
2026-12-03 11:47:34 UTC  CROP  P13 P13_c01.jpg scan_box=463,953,634,1049 size=700x393
2026-12-03 11:47:34 UTC  CROP  P14 P14_c01.jpg scan_box=776,1030,936,1118 size=700x385
2026-12-03 11:47:35 UTC  CROP  P15 P15_c01.jpg scan_box=496,1122,763,1195 size=700x191
2026-12-03 11:47:35 UTC  CROP  P18 P18_c01.jpg scan_box=765,1482,1155,1597 size=700x206
2026-12-03 11:47:35 UTC  CROP  P19 P19_c01.jpg scan_box=807,1764,1151,1940 size=700x358
2026-12-03 11:47:35 UTC  CROP  P23 P23_c01.jpg scan_box=1226,2108,1346,2203 size=700x554
2026-12-03 11:47:35 UTC  CROP  P24 P24_c01.jpg scan_box=601,2182,946,2280 size=700x199
2026-12-03 11:47:35 UTC  CROP  P24 P24_c02.jpg scan_box=1111,2193,1457,2327 size=700x271
2026-12-03 11:47:35 UTC  CROP  P25 P25_c01.jpg scan_box=3,1215,550,1778 size=680x700
2026-12-03 11:47:36 UTC  CROP  P25 P25_c02.jpg scan_box=3,857,630,1292 size=700x486
2026-12-03 11:47:36 UTC  CROP  P25 P25_c03.jpg scan_box=19,570,734,953 size=700x375
2026-12-03 11:50:47 UTC  READINGS  places=19 letters=35 seen_sha256=508162d27dc75e18cfc47a653b3debf4412b5f09e6f4cf547c5e217998a9a69c
2026-12-03 11:52:24 UTC  CROP  P18 P18_c02.jpg scan_box=397,1586,802,1956 size=700x640
2026-12-03 11:55:46 UTC  APPLY  places=19 changed=13 page_sha256=d2b6f721838b1f4334ce00b9b427714f1d7c316176798c596d32f9393b65e2e6 answers_sha256=f8ad4f3cf94e0c85243afd06f8f96bba515fc85a45fb59789491ddcc7924c0ec unknown_commands=0
2026-12-03 11:55:46 UTC  DONE  all conditions hold
```
