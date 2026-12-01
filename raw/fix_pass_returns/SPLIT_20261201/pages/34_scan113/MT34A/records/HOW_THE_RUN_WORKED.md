# How the run worked: MT34A_34_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_113

Page: cote 34, scan 113. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:13:22 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 14:13:38 UTC  CROP  P02 P02_c01.jpg scan_box=326,272,529,356 size=700x290
2026-12-01 14:13:38 UTC  CROP  P02 P02_c02.jpg scan_box=581,272,916,387 size=700x240
2026-12-01 14:13:39 UTC  CROP  P02 P02_c03.jpg scan_box=1001,267,1314,372 size=700x235
2026-12-01 14:13:40 UTC  CROP  P02 P02_c04.jpg scan_box=811,407,1059,492 size=700x240
2026-12-01 14:13:40 UTC  CROP  P04 P04_c01.jpg scan_box=658,512,989,579 size=700x142
2026-12-01 14:13:41 UTC  CROP  P05 P05_c01.jpg scan_box=606,563,870,640 size=700x204
2026-12-01 14:13:41 UTC  CROP  P05 P05_c02.jpg scan_box=1278,528,1670,645 size=700x209
2026-12-01 14:13:42 UTC  CROP  P06 P06_c01.jpg scan_box=319,626,1029,726 size=700x99
2026-12-01 14:13:42 UTC  CROP  P07 P07_c01.jpg scan_box=344,713,738,808 size=700x169
2026-12-01 14:13:43 UTC  CROP  P08 P08_c01.jpg scan_box=669,803,924,890 size=700x239
2026-12-01 14:13:43 UTC  CROP  P08 P08_c02.jpg scan_box=997,801,1226,883 size=700x251
2026-12-01 14:13:44 UTC  CROP  P08 P08_c03.jpg scan_box=1295,796,1654,887 size=700x177
2026-12-01 14:13:45 UTC  CROP  P12 P12_c01.jpg scan_box=1066,1163,1282,1233 size=700x227
2026-12-01 14:13:58 UTC  CROP  P14 P14_c01.jpg scan_box=779,1429,1114,1501 size=700x150
2026-12-01 14:13:58 UTC  CROP  P15 P15_c01.jpg scan_box=631,1508,811,1596 size=700x342
2026-12-01 14:13:58 UTC  CROP  P15 P15_c02.jpg scan_box=682,1492,888,1569 size=700x262
2026-12-01 14:13:59 UTC  CROP  P16 P16_c01.jpg scan_box=1078,1510,1180,1572 size=700x425
2026-12-01 14:13:59 UTC  CROP  P18 P18_c01.jpg scan_box=1397,1502,1482,1573 size=700x585
2026-12-01 14:14:00 UTC  CROP  P19 P19_c01.jpg scan_box=447,1723,638,1806 size=700x304
2026-12-01 14:14:27 UTC  READINGS  places=12 letters=24 seen_sha256=f00874d1653fcb4936c3587a0c950836b11322eac5a7e2698514d8e16ee0ca4e
2026-12-01 14:14:53 UTC  CROP  P02 P02_c05.jpg scan_box=447,172,791,269 size=700x197
2026-12-01 14:14:53 UTC  CROP  P07 P07_c02.jpg scan_box=340,706,737,776 size=700x123
2026-12-01 14:14:53 UTC  CROP  P12 P12_c02.jpg scan_box=1094,1160,1289,1228 size=700x244
2026-12-01 14:14:54 UTC  CROP  P14 P14_c02.jpg scan_box=786,1432,1632,1505 size=700x60
2026-12-01 14:14:54 UTC  CROP  P15 P15_c03.jpg scan_box=626,1487,996,1606 size=700x225
2026-12-01 14:15:54 UTC  APPLY  places=12 changed=3 page_sha256=40a9e724ff129c136645b7406155dc17d41a25b2d7990af0b6265443e8c7a73c answers_sha256=d83b36339a71b8715b40a9c1736c3d2abe8154ee3b42bb1657af710eea69e15d unknown_commands=0
2026-12-01 14:15:55 UTC  DONE  all conditions hold
2026-12-01 14:47:51 UTC  APPLY  places=12 changed=3 page_sha256=40a9e724ff129c136645b7406155dc17d41a25b2d7990af0b6265443e8c7a73c answers_sha256=3dd7686b1522db362b44247834ef81da05dfb2451826e1ce6d76e9e5e0989505 unknown_commands=0
2026-12-01 14:47:51 UTC  DONE  all conditions hold
2026-12-01 14:48:07 UTC  DONE  all conditions hold
```
