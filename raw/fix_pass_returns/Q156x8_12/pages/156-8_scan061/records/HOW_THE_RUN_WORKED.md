# How the run worked: Q156x8_12_156-8_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_12_156-8_061

Page: cote 156-8, scan 61. Written by tools/done.py from out/progress.log, 2026-12-03 14:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 2 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: P04 (none (G01 x0.92)), P05 (none (G02 x0.94)).

## The log

```
2026-12-03 14:10:27 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=19
2026-12-03 14:11:20 UTC  CROP  P02 P02_c01.jpg scan_box=1319,182,1661,279 size=700x199
2026-12-03 14:11:21 UTC  CROP  P03 P03_c01.jpg scan_box=300,411,946,537 size=700x137
2026-12-03 14:11:21 UTC  CROP  P06 P06_c01.jpg scan_box=596,847,1031,955 size=700x174 on=G02
2026-12-03 14:11:21 UTC  CROP  P06 P06_c02.jpg scan_box=1080,864,1218,933 size=700x350 on=G02
2026-12-03 14:11:21 UTC  CROP  P08 P08_c01.jpg scan_box=466,1249,564,1328 size=700x564
2026-12-03 14:11:21 UTC  CROP  P08 P08_c02.jpg scan_box=961,1208,1116,1284 size=700x343
2026-12-03 14:11:22 UTC  CROP  P10 P10_c01.jpg scan_box=1315,1278,1479,1357 size=700x337
2026-12-03 14:11:22 UTC  CROP  P11 P11_c01.jpg scan_box=1401,1217,1573,1318 size=700x411
2026-12-03 14:11:22 UTC  CROP  P12 P12_c01.jpg scan_box=336,1436,542,1526 size=700x306
2026-12-03 14:11:22 UTC  CROP  P14 P14_c01.jpg scan_box=561,1537,698,1629 size=700x470
2026-12-03 14:11:22 UTC  CROP  P15 P15_c01.jpg scan_box=876,1491,1088,1613 size=700x403
2026-12-03 14:11:22 UTC  CROP  P16 P16_c01.jpg scan_box=609,1711,989,1800 size=700x164
2026-12-03 14:11:23 UTC  CROP  P16 P16_c02.jpg scan_box=1195,1679,1643,1763 size=700x131
2026-12-03 14:11:23 UTC  CROP  P17 P17_c01.jpg scan_box=367,1852,556,1938 size=700x319
2026-12-03 14:11:23 UTC  CROP  P18 P18_c01.jpg scan_box=812,1830,988,1913 size=700x330
2026-12-03 14:11:23 UTC  CROP  P19 P19_c01.jpg scan_box=591,1900,974,2034 size=700x245
2026-12-03 14:11:23 UTC  CROP  P19 P19_c02.jpg scan_box=1047,1880,1469,1999 size=700x197
2026-12-03 14:12:30 UTC  READINGS  places=17 letters=34 seen_sha256=11543fe2ffd79c359abfdb3985020c9633f612b662c588cf9b1257bf4bbbbdec
2026-12-03 14:13:19 UTC  CROP  P03 P03_c02.jpg scan_box=331,443,477,495 size=700x249
2026-12-03 14:13:19 UTC  CROP  P15 P15_c02.jpg scan_box=672,1526,821,1578 size=700x244
2026-12-03 14:13:42 UTC  CROP  P03 P03_c03.jpg scan_box=331,454,475,531 size=700x374
2026-12-03 14:14:58 UTC  APPLY  places=17 changed=10 page_sha256=00a40bb80563ba9ae5b44f322d5ca2d8564f2e4434766b64ef218d7fca9330a6 answers_sha256=639a09d761ec4ec3a9b548904c69ebbc631635f1b9bc11096fd566724e0ca11a unknown_commands=0
2026-12-03 14:14:58 UTC  DONE  all conditions hold
```
