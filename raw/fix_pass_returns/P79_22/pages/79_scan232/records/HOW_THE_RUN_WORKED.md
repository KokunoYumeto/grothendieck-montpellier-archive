# How the run worked: P79_22_79_232

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_22_79_232

Page: cote 79, scan 232. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:48 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=25
2026-12-02 08:25:45 UTC  CROP  P01 P01_c01.jpg scan_box=549,35,617,112 size=618x700
2026-12-02 08:25:45 UTC  CROP  P02 P02_c01.jpg scan_box=1180,41,1389,125 size=700x281
2026-12-02 08:25:45 UTC  CROP  P04 P04_c01.jpg scan_box=405,200,523,255 size=700x326
2026-12-02 08:25:45 UTC  CROP  P05 P05_c01.jpg scan_box=1040,241,1429,359 size=700x212
2026-12-02 08:25:46 UTC  CROP  P05 P05_c02.jpg scan_box=927,494,1321,588 size=700x167
2026-12-02 08:25:46 UTC  CROP  P06 P06_c01.jpg scan_box=718,619,1042,755 size=700x294
2026-12-02 08:25:46 UTC  CROP  P07 P07_c01.jpg scan_box=318,852,754,954 size=700x164
2026-12-02 08:25:46 UTC  CROP  P08 P08_c01.jpg scan_box=779,901,898,973 size=700x424
2026-12-02 08:25:46 UTC  CROP  P10 P10_c01.jpg scan_box=952,1008,1144,1094 size=700x314
2026-12-02 08:25:46 UTC  CROP  P11 P11_c01.jpg scan_box=790,1097,1165,1175 size=700x146
2026-12-02 08:25:46 UTC  CROP  P12 P12_c01.jpg scan_box=851,1125,1292,1249 size=700x197
2026-12-02 08:25:47 UTC  CROP  P13 P13_c01.jpg scan_box=551,1172,840,1251 size=700x191
2026-12-02 08:25:47 UTC  CROP  P14 P14_c01.jpg scan_box=460,1267,707,1379 size=700x317
2026-12-02 08:25:47 UTC  CROP  P16 P16_c01.jpg scan_box=892,1232,1080,1349 size=700x436
2026-12-02 08:25:47 UTC  CROP  P17 P17_c01.jpg scan_box=568,1441,1007,1549 size=700x172
2026-12-02 08:25:47 UTC  CROP  P17 P17_c02.jpg scan_box=1103,1396,1462,1513 size=700x228
2026-12-02 08:25:47 UTC  CROP  P18 P18_c01.jpg scan_box=601,1601,864,1674 size=700x194 on=G05
2026-12-02 08:25:47 UTC  CROP  P18 P18_c02.jpg scan_box=1148,1539,1556,1671 size=700x226 on=G05
2026-12-02 08:25:48 UTC  CROP  P19 P19_c01.jpg scan_box=469,1739,882,1817 size=700x132
2026-12-02 08:25:48 UTC  CROP  P20 P20_c01.jpg scan_box=715,1805,1091,1910 size=700x195
2026-12-02 08:25:48 UTC  CROP  P21 P21_c01.jpg scan_box=1360,1910,1459,1972 size=700x438
2026-12-02 08:25:48 UTC  CROP  P24 P24_c01.jpg scan_box=1027,2104,1371,2241 size=700x279
2026-12-02 08:25:48 UTC  CROP  P26 P26_c01.jpg scan_box=33,944,524,1357 size=700x589
2026-12-02 08:25:48 UTC  CROP  P26 P26_c02.jpg scan_box=72,1222,573,1508 size=700x400
2026-12-02 08:25:48 UTC  CROP  P27 P27_c01.jpg scan_box=16,1434,534,1866 size=700x584
2026-12-02 08:25:49 UTC  CROP  P27 P27_c02.jpg scan_box=5,1812,142,1919 size=700x547
2026-12-02 08:26:22 UTC  CROP  P27 P27_c03.jpg scan_box=3,1867,116,2071 size=388x700 on=page.jpg
2026-12-02 08:26:22 UTC  CROP  P05 P05_c03.jpg scan_box=775,431,1022,523 size=700x261
2026-12-02 08:27:42 UTC  READINGS  places=23 letters=46 seen_sha256=66c340ff80cc5f1f12436b9f88482f7c8c8d2567b4efcb95ca57af35c7c7cbfb
2026-12-02 08:32:20 UTC  APPLY  places=23 changed=6 page_sha256=59b4adc0ee31f152585a2cd5c6d11839448fa18f2c1f930d1365eb9842592632 answers_sha256=3b0790ffbf06f08a269b0ff2044deefbeb66bb02cacfac0ab977712805fd3b56 unknown_commands=0
2026-12-02 08:32:20 UTC  DONE  all conditions hold
2026-12-02 08:35:02 UTC  APPLY  places=23 changed=6 page_sha256=59b4adc0ee31f152585a2cd5c6d11839448fa18f2c1f930d1365eb9842592632 answers_sha256=74a22fe38db7ee1b93dc39019a015317d3e474e73bd1ef5dbb41d0114aa2b6f2 unknown_commands=0
2026-12-02 08:35:02 UTC  DONE  all conditions hold
```
