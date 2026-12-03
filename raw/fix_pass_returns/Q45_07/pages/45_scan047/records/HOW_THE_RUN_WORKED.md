# How the run worked: Q45_07_45_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_07_45_047

Page: cote 45, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 20:52:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 8 |
| medium | 11 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:32 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=28
2026-12-03 20:44:42 UTC  CROP  P01 P01_c01.jpg scan_box=245,66,1031,160 size=700x84
2026-12-03 20:44:42 UTC  CROP  P02 P02_c01.jpg scan_box=1167,90,1448,176 size=700x214
2026-12-03 20:44:42 UTC  CROP  P03 P03_c01.jpg scan_box=400,165,602,244 size=700x274
2026-12-03 20:44:43 UTC  CROP  P04 P04_c01.jpg scan_box=460,251,709,340 size=700x250
2026-12-03 20:44:43 UTC  CROP  P04 P04_c02.jpg scan_box=701,245,1038,341 size=700x199
2026-12-03 20:44:43 UTC  CROP  P05 P05_c01.jpg scan_box=1193,242,1437,339 size=700x278
2026-12-03 20:44:43 UTC  CROP  P06 P06_c01.jpg scan_box=404,328,616,416 size=700x291
2026-12-03 20:44:43 UTC  CROP  P07 P07_c01.jpg scan_box=363,415,800,494 size=700x127
2026-12-03 20:44:43 UTC  CROP  P07 P07_c02.jpg scan_box=797,406,1264,580 size=700x261
2026-12-03 20:44:43 UTC  CROP  P08 P08_c01.jpg scan_box=299,541,478,608 size=700x262
2026-12-03 20:44:43 UTC  CROP  P09 P09_c01.jpg scan_box=713,573,919,646 size=700x248
2026-12-03 20:44:43 UTC  CROP  P10 P10_c01.jpg scan_box=1418,512,1571,624 size=700x512
2026-12-03 20:44:43 UTC  CROP  P11 P11_c01.jpg scan_box=605,650,795,741 size=700x335
2026-12-03 20:44:43 UTC  CROP  P12 P12_c01.jpg scan_box=828,644,1044,733 size=700x288
2026-12-03 20:44:43 UTC  CROP  P14 P14_c01.jpg scan_box=1041,734,1458,810 size=700x128
2026-12-03 20:44:43 UTC  CROP  P15 P15_c01.jpg scan_box=1268,808,1639,907 size=700x187
2026-12-03 20:46:16 UTC  CROP  P16 P16_c01.jpg scan_box=446,894,663,980 size=700x277
2026-12-03 20:46:16 UTC  CROP  P18 P18_c01.jpg scan_box=1338,886,1558,972 size=700x274
2026-12-03 20:46:16 UTC  CROP  P19 P19_c01.jpg scan_box=704,974,1005,1074 size=700x233
2026-12-03 20:46:16 UTC  CROP  P20 P20_c01.jpg scan_box=702,1079,892,1164 size=700x313
2026-12-03 20:46:16 UTC  CROP  P21 P21_c01.jpg scan_box=457,1148,817,1316 size=700x327
2026-12-03 20:46:16 UTC  CROP  P21 P21_c02.jpg scan_box=776,1146,1132,1312 size=700x326
2026-12-03 20:46:17 UTC  CROP  P22 P22_c01.jpg scan_box=351,1454,567,1528 size=700x240
2026-12-03 20:46:17 UTC  CROP  P23 P23_c01.jpg scan_box=559,1461,852,1520 size=700x141
2026-12-03 20:46:17 UTC  CROP  P24 P24_c01.jpg scan_box=854,1442,1034,1524 size=700x319
2026-12-03 20:46:17 UTC  CROP  P25 P25_c01.jpg scan_box=1167,1440,1334,1511 size=700x298
2026-12-03 20:46:17 UTC  CROP  P26 P26_c01.jpg scan_box=1318,1430,1588,1512 size=700x213
2026-12-03 20:46:17 UTC  CROP  P27 P27_c01.jpg scan_box=1259,1500,1493,1587 size=700x260
2026-12-03 20:46:17 UTC  CROP  P28 P28_c01.jpg scan_box=1491,1505,1627,1568 size=700x324
2026-12-03 20:46:17 UTC  CROP  P29 P29_c01.jpg scan_box=96,1564,381,1749 size=700x454 on=G04
2026-12-03 20:46:17 UTC  CROP  P30 P30_c01.jpg scan_box=69,1662,601,1894 size=700x305
2026-12-03 20:46:17 UTC  CROP  P30 P30_c02.jpg scan_box=73,1846,606,2081 size=700x309
2026-12-03 20:47:02 UTC  READINGS  places=28 letters=53 seen_sha256=ee442e30790903a6b501949849b676222427f82d43e57e8eeabc3e1aec9c0d81
2026-12-03 20:48:27 UTC  APPLY  places=28 changed=17 page_sha256=dc80980a2b10947e75f206a506998e622e7575c4db18788db6a6ff706e3ecd36 answers_sha256=8b0932f79f173988e2d5ecaada68d9d04c60671bc3fcb2bc1722ff274e4eee7c unknown_commands=0
2026-12-03 20:48:27 UTC  DONE  all conditions hold
2026-12-03 20:52:57 UTC  DONE  all conditions hold
```
