# How the run worked: Q157x4_43_157-4_215

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_43_157-4_215

Page: cote 157-4, scan 215. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-03 17:03:27 UTC  CROP  P01 P01_c01.jpg scan_box=859,127,1000,181 size=700x268
2026-12-03 17:03:27 UTC  CROP  P03 P03_c01.jpg scan_box=1445,389,1602,476 size=700x388
2026-12-03 17:03:28 UTC  CROP  P03 P03_c02.jpg scan_box=1222,475,1379,577 size=700x455
2026-12-03 17:03:28 UTC  CROP  P04 P04_c01.jpg scan_box=1093,598,1279,687 size=700x335
2026-12-03 17:03:28 UTC  CROP  P07 P07_c01.jpg scan_box=976,893,1082,991 size=700x647
2026-12-03 17:03:29 UTC  CROP  P08 P08_c01.jpg scan_box=1378,878,1528,959 size=700x378
2026-12-03 17:03:29 UTC  CROP  P09 P09_c01.jpg scan_box=683,1029,971,1152 size=700x299
2026-12-03 17:03:29 UTC  CROP  P11 P11_c01.jpg scan_box=260,1522,493,1648 size=700x379
2026-12-03 17:03:29 UTC  CROP  P11 P11_c02.jpg scan_box=1046,1448,1427,1585 size=700x252
2026-12-03 17:03:30 UTC  CROP  P14 P14_c01.jpg scan_box=962,1797,1532,1918 size=700x149
2026-12-03 17:03:30 UTC  CROP  P15 P15_c01.jpg scan_box=572,1924,770,1998 size=700x262 on=G04
2026-12-03 17:03:30 UTC  CROP  P16 P16_c01.jpg scan_box=313,2009,513,2103 size=700x329 on=G04
2026-12-03 17:03:31 UTC  CROP  P16 P16_c02.jpg scan_box=578,1993,962,2174 size=700x330 on=G04
2026-12-03 17:03:31 UTC  CROP  P17 P17_c01.jpg scan_box=1199,1939,1393,2016 size=700x278 on=G04
2026-12-03 17:04:26 UTC  READINGS  places=11 letters=11 seen_sha256=b56d0479d26db36e911dd16f82c2dbb0529e95501a4340ad3e38ff60d3bc392b
2026-12-03 17:05:22 UTC  CROP  X01 X01_c01.jpg scan_box=293,1398,402,1462 size=700x411 on=G03
2026-12-03 17:05:22 UTC  CROP  X02 X02_c01.jpg scan_box=1449,1945,1604,2027 size=700x370 on=G04
2026-12-03 17:06:37 UTC  APPLY  places=11 changed=9 page_sha256=621b9b5bb18c460d04495929b699fecba02c32f37af0280d1b85c11102a6e63f answers_sha256=aa9d170709ba717dd52b045bd97372c4eb3f88c8c5b47cb08ad126e88653082e unknown_commands=0
2026-12-03 17:06:37 UTC  DONE  all conditions hold
2026-12-03 17:19:17 UTC  DONE  all conditions hold
```
