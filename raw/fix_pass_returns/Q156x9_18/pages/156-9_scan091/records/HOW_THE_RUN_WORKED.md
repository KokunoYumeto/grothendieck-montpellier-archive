# How the run worked: Q156x9_18_156-9_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_18_156-9_091

Page: cote 156-9, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:00 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-03 15:17:06 UTC  CROP  P01 P01_c01.jpg scan_box=526,136,1090,308 size=700x213
2026-12-03 15:17:06 UTC  CROP  P02 P02_c01.jpg scan_box=591,333,1196,442 size=700x126
2026-12-03 15:17:07 UTC  CROP  P02 P02_c02.jpg scan_box=1201,296,1664,429 size=700x201
2026-12-03 15:17:07 UTC  CROP  P03 P03_c01.jpg scan_box=288,588,836,706 size=700x151
2026-12-03 15:17:07 UTC  CROP  P03 P03_c02.jpg scan_box=1155,544,1651,675 size=700x185
2026-12-03 15:17:08 UTC  CROP  P05 P05_c01.jpg scan_box=407,1142,735,1349 size=700x442
2026-12-03 15:17:08 UTC  CROP  P05 P05_c02.jpg scan_box=902,1111,1268,1347 size=700x451
2026-12-03 15:17:08 UTC  CROP  P06 P06_c01.jpg scan_box=564,1358,1016,1452 size=700x146
2026-12-03 15:17:08 UTC  CROP  P06 P06_c02.jpg scan_box=299,1472,861,1553 size=700x101
2026-12-03 15:17:09 UTC  CROP  P07 P07_c01.jpg scan_box=478,1543,627,1615 size=700x338
2026-12-03 15:17:09 UTC  CROP  P08 P08_c01.jpg scan_box=1471,1667,1595,1762 size=700x536
2026-12-03 15:17:09 UTC  CROP  P11 P11_c01.jpg scan_box=910,1961,1063,2045 size=700x384
2026-12-03 15:17:09 UTC  CROP  P12 P12_c01.jpg scan_box=523,2030,713,2133 size=700x379
2026-12-03 15:17:10 UTC  CROP  P13 P13_c01.jpg scan_box=830,1994,1383,2097 size=700x130
2026-12-03 15:17:10 UTC  CROP  P14 P14_c01.jpg scan_box=301,2158,474,2250 size=700x372
2026-12-03 15:18:03 UTC  READINGS  places=11 letters=21 seen_sha256=1f806c3ffbbd04c4e0ea741e08ac9a69a075b1b894a822b72b8c4e900e90a6f4
2026-12-03 15:22:44 UTC  APPLY  places=11 changed=8 page_sha256=c4e2dbce3046dd3a8575fef23c87c5527e21d4e805431ebda638c714224fc362 answers_sha256=fe605e354cfc3d41e6cc01ec3dad59367f93da1c2c58d1de44baedeef3a767be unknown_commands=0
2026-12-03 15:22:44 UTC  DONE  all conditions hold
2026-12-03 15:23:25 UTC  DONE  all conditions hold
```
