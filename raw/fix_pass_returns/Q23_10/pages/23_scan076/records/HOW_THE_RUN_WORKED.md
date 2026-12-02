# How the run worked: Q23_10_23_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_10_23_076

Page: cote 23, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 5 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:01 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=30
2026-12-02 11:53:02 UTC  CROP  P01 P01_c01.jpg scan_box=694,77,909,156 size=700x257
2026-12-02 11:53:03 UTC  CROP  P02 P02_c01.jpg scan_box=828,172,1331,240 size=700x95
2026-12-02 11:53:03 UTC  CROP  P03 P03_c01.jpg scan_box=1017,128,1307,193 size=700x157
2026-12-02 11:53:03 UTC  CROP  P04 P04_c01.jpg scan_box=1257,244,1384,302 size=700x320
2026-12-02 11:53:03 UTC  CROP  P05 P05_c01.jpg scan_box=1225,299,1337,368 size=700x431
2026-12-02 11:53:03 UTC  CROP  P07 P07_c01.jpg scan_box=1549,323,1637,407 size=700x668
2026-12-02 11:53:04 UTC  CROP  P08 P08_c01.jpg scan_box=348,511,540,592 size=700x295
2026-12-02 11:53:04 UTC  CROP  P09 P09_c01.jpg scan_box=504,637,634,709 size=700x388
2026-12-02 11:53:04 UTC  CROP  P11 P11_c01.jpg scan_box=921,758,1255,846 size=700x184
2026-12-02 11:53:04 UTC  CROP  P16 P16_c01.jpg scan_box=584,1261,1047,1348 size=700x132
2026-12-02 11:53:04 UTC  CROP  P16 P16_c02.jpg scan_box=590,1360,1081,1484 size=700x177
2026-12-02 11:53:05 UTC  CROP  P18 P18_c01.jpg scan_box=815,1633,899,1688 size=700x458
2026-12-02 11:53:05 UTC  CROP  P19 P19_c01.jpg scan_box=479,1710,581,1768 size=700x398
2026-12-02 11:53:05 UTC  CROP  P21 P21_c01.jpg scan_box=280,1808,503,1879 size=700x223
2026-12-02 11:53:05 UTC  CROP  P22 P22_c01.jpg scan_box=612,1860,722,1933 size=700x465
2026-12-02 11:53:06 UTC  CROP  P23 P23_c01.jpg scan_box=878,1855,1021,1914 size=700x289
2026-12-02 11:53:06 UTC  CROP  P25 P25_c01.jpg scan_box=1264,1832,1424,1902 size=700x306
2026-12-02 11:53:06 UTC  CROP  P27 P27_c01.jpg scan_box=660,1947,853,2023 size=700x276
2026-12-02 11:53:06 UTC  CROP  P29 P29_c01.jpg scan_box=323,1996,629,2079 size=700x190
2026-12-02 11:53:06 UTC  CROP  P30 P30_c01.jpg scan_box=328,2074,817,2141 size=700x96
2026-12-02 11:54:06 UTC  CROP  P03 P03_c02.jpg scan_box=1107,220,1299,257 size=700x135
2026-12-02 11:54:06 UTC  CROP  P16 P16_c03.jpg scan_box=663,1411,741,1482 size=700x637
2026-12-02 11:54:41 UTC  READINGS  places=19 letters=38 seen_sha256=09fa52e93d8341003aa480cca95b340401e08f2038fac4295ace0adbfd12dc06
2026-12-02 11:55:07 UTC  CROP  P03 P03_c03.jpg scan_box=624,211,1025,261 size=700x87
2026-12-02 11:55:07 UTC  CROP  P03 P03_c04.jpg scan_box=1292,149,1602,203 size=700x122
2026-12-02 11:58:14 UTC  APPLY  places=19 changed=4 page_sha256=ad7922fe99aea43f6af95719db9431c32b3ed0859a1b11e3e8f1b989c1df8678 answers_sha256=16714385c809c9bf3ff7f216b56c8f031fb4f79988f0bd402b7b8f814552dd0f unknown_commands=0
2026-12-02 11:58:14 UTC  DONE  all conditions hold
2026-12-02 12:17:25 UTC  DONE  all conditions hold
2026-12-02 12:21:50 UTC  DONE  all conditions hold
```
