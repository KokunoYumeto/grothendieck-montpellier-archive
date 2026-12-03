# How the run worked: Q156x9_20_156-9_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_20_156-9_100

Page: cote 156-9, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:23:42 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-03 14:25:08 UTC  CROP  P01 P01_c01.jpg scan_box=1268,101,1471,177 size=700x262
2026-12-03 14:25:08 UTC  CROP  P02 P02_c01.jpg scan_box=296,198,822,313 size=700x153
2026-12-03 14:25:08 UTC  CROP  P03 P03_c01.jpg scan_box=1412,175,1676,299 size=700x329 on=page.jpg
2026-12-03 14:25:09 UTC  CROP  P04 P04_c01.jpg scan_box=906,280,1281,373 size=700x174
2026-12-03 14:25:09 UTC  CROP  P05 P05_c01.jpg scan_box=1432,283,1666,389 size=700x317
2026-12-03 14:25:09 UTC  CROP  P06 P06_c01.jpg scan_box=968,387,1360,489 size=700x182
2026-12-03 14:25:09 UTC  CROP  P07 P07_c01.jpg scan_box=433,516,646,588 size=700x237
2026-12-03 14:25:09 UTC  CROP  P08 P08_c01.jpg scan_box=872,499,1201,586 size=700x185
2026-12-03 14:25:09 UTC  CROP  P09 P09_c01.jpg scan_box=1355,495,1498,565 size=700x343
2026-12-03 14:25:09 UTC  CROP  P10 P10_c01.jpg scan_box=726,709,1044,786 size=700x169
2026-12-03 14:25:10 UTC  CROP  P11 P11_c01.jpg scan_box=864,739,1218,844 size=700x208
2026-12-03 14:25:10 UTC  CROP  P11 P11_c02.jpg scan_box=1175,731,1613,840 size=700x174
2026-12-03 14:25:10 UTC  CROP  P12 P12_c01.jpg scan_box=293,1218,681,1326 size=700x195
2026-12-03 14:25:10 UTC  CROP  P13 P13_c01.jpg scan_box=911,1391,1152,1503 size=700x325
2026-12-03 14:25:10 UTC  CROP  P14 P14_c01.jpg scan_box=1448,1384,1575,1447 size=700x347
2026-12-03 14:25:10 UTC  CROP  P15 P15_c01.jpg scan_box=232,1638,485,1766 size=700x354
2026-12-03 14:25:11 UTC  CROP  P16 P16_c01.jpg scan_box=1186,2003,1482,2112 size=700x258
2026-12-03 14:25:11 UTC  CROP  P17 P17_c01.jpg scan_box=1263,2097,1585,2196 size=700x215
2026-12-03 14:27:05 UTC  READINGS  places=17 letters=27 seen_sha256=6a033fc9aecd07d07d360637354164e269fc9ec8ad27b21a5675c5d05ac0a6a1
2026-12-03 14:28:58 UTC  APPLY  places=17 changed=13 page_sha256=b5719d452dc556c8c7e7a615393d70c5abaeea3f8f26c9843683a8b521cfdbca answers_sha256=e50ba408a0d53ceaa6583cfc4b5523d2e5c735e385df559f08a2c7836d043655 unknown_commands=0
2026-12-03 14:28:58 UTC  DONE  all conditions hold
2026-12-03 14:50:46 UTC  DONE  all conditions hold
```
