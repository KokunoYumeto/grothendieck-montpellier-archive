# How the run worked: Q49_02_49_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_02_49_008

Page: cote 49, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:16 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=25
2026-12-02 09:04:55 UTC  CROP  P01 P01_c01.jpg scan_box=961,68,1055,139 size=700x529
2026-12-02 09:04:56 UTC  CROP  P02 P02_c01.jpg scan_box=1115,92,1257,194 size=700x503
2026-12-02 09:04:56 UTC  CROP  P04 P04_c01.jpg scan_box=1578,206,1644,279 size=633x700
2026-12-02 09:04:56 UTC  CROP  P05 P05_c01.jpg scan_box=318,287,457,358 size=700x358
2026-12-02 09:04:56 UTC  CROP  P06 P06_c01.jpg scan_box=522,289,684,357 size=700x294
2026-12-02 09:04:56 UTC  CROP  P07 P07_c01.jpg scan_box=916,282,1174,362 size=700x217
2026-12-02 09:04:56 UTC  CROP  P09 P09_c01.jpg scan_box=313,398,391,443 size=700x404
2026-12-02 09:04:57 UTC  CROP  P10 P10_c01.jpg scan_box=1265,394,1467,441 size=700x163
2026-12-02 09:04:57 UTC  CROP  P11 P11_c01.jpg scan_box=910,481,1031,546 size=700x376
2026-12-02 09:04:57 UTC  CROP  P12 P12_c01.jpg scan_box=473,567,750,636 size=700x174
2026-12-02 09:04:57 UTC  CROP  P13 P13_c01.jpg scan_box=1140,672,1213,726 size=700x518
2026-12-02 09:04:58 UTC  CROP  P14 P14_c01.jpg scan_box=1235,761,1479,860 size=700x284
2026-12-02 09:04:58 UTC  CROP  P15 P15_c01.jpg scan_box=1495,786,1589,834 size=700x357
2026-12-02 09:04:58 UTC  CROP  P16 P16_c01.jpg scan_box=485,880,1021,946 size=700x86
2026-12-02 09:04:58 UTC  CROP  P17 P17_c01.jpg scan_box=1282,956,1570,1048 size=700x224 on=page.jpg
2026-12-02 09:04:58 UTC  CROP  P18 P18_c01.jpg scan_box=738,1178,948,1268 size=700x300
2026-12-02 09:04:58 UTC  CROP  P18 P18_c02.jpg scan_box=1053,1177,1328,1290 size=700x288
2026-12-02 09:04:59 UTC  CROP  P20 P20_c01.jpg scan_box=667,1290,953,1359 size=700x169
2026-12-02 09:04:59 UTC  CROP  P22 P22_c01.jpg scan_box=766,1614,935,1676 size=700x257
2026-12-02 09:04:59 UTC  CROP  P23 P23_c01.jpg scan_box=1385,1632,1597,1708 size=700x251
2026-12-02 09:04:59 UTC  CROP  P24 P24_c01.jpg scan_box=1411,1715,1657,1777 size=700x176
2026-12-02 09:04:59 UTC  CROP  P25 P25_c01.jpg scan_box=1244,1793,1360,1868 size=700x453
2026-12-02 09:04:59 UTC  CROP  P26 P26_c01.jpg scan_box=56,342,302,577 size=700x669
2026-12-02 09:06:41 UTC  READINGS  places=24 letters=47 seen_sha256=019a400efe8eeaa9c7055b434b94baf35a649317f0213bc7507850ab3734ae6c
2026-12-02 09:08:30 UTC  CROP  P01 P01_c02.jpg scan_box=307,105,515,168 size=700x212
2026-12-02 09:08:31 UTC  CROP  P16 P16_c02.jpg scan_box=643,882,1026,939 size=700x104
2026-12-02 09:10:34 UTC  APPLY  places=24 changed=7 page_sha256=3cdb214249e30fbd2c4e99627058f36bcc1832bde95bdc6ed0c61cbfc83c48c2 answers_sha256=7b5093364dd7c80535290d1470bdb512f75feb0f5bd70e9fd5b0de715e72a79c unknown_commands=0
2026-12-02 09:10:34 UTC  DONE  all conditions hold
2026-12-02 09:24:34 UTC  DONE  all conditions hold
```
