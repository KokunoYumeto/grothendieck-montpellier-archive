# How the run worked: Q91_03_91_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_03_91_019

Page: cote 91, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:32 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=31
2026-12-02 12:24:24 UTC  CROP  P01 P01_c01.jpg scan_box=258,66,469,148 size=700x272
2026-12-02 12:24:24 UTC  CROP  P02 P02_c01.jpg scan_box=647,58,720,112 size=700x518
2026-12-02 12:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=798,51,1192,136 size=700x151
2026-12-02 12:24:25 UTC  CROP  P04 P04_c01.jpg scan_box=271,160,587,229 size=700x153
2026-12-02 12:24:25 UTC  CROP  P05 P05_c01.jpg scan_box=795,164,926,229 size=700x347
2026-12-02 12:24:25 UTC  CROP  P06 P06_c01.jpg scan_box=1213,253,1520,320 size=700x153
2026-12-02 12:24:26 UTC  CROP  P07 P07_c01.jpg scan_box=946,357,1066,422 size=700x379
2026-12-02 12:24:26 UTC  CROP  P09 P09_c01.jpg scan_box=301,530,390,599 size=700x543
2026-12-02 12:24:26 UTC  CROP  P10 P10_c01.jpg scan_box=1289,525,1381,588 size=700x479
2026-12-02 12:24:26 UTC  CROP  P12 P12_c01.jpg scan_box=313,733,568,814 size=700x222
2026-12-02 12:24:27 UTC  CROP  P14 P14_c01.jpg scan_box=631,927,790,1033 size=700x467
2026-12-02 12:24:27 UTC  CROP  P14 P14_c02.jpg scan_box=840,925,1251,1017 size=700x157
2026-12-02 12:24:27 UTC  CROP  P16 P16_c01.jpg scan_box=782,1023,873,1105 size=700x631
2026-12-02 12:24:27 UTC  CROP  P23 P23_c01.jpg scan_box=1033,1272,1494,1373 size=700x153
2026-12-02 12:24:28 UTC  CROP  P24 P24_c01.jpg scan_box=700,1409,1021,1487 size=700x170
2026-12-02 12:24:28 UTC  CROP  P25 P25_c01.jpg scan_box=808,1487,1056,1577 size=700x254
2026-12-02 12:24:28 UTC  CROP  P26 P26_c01.jpg scan_box=316,1582,809,1664 size=700x116
2026-12-02 12:24:28 UTC  CROP  P27 P27_c01.jpg scan_box=1300,1600,1655,1677 size=700x152
2026-12-02 12:24:28 UTC  CROP  P28 P28_c01.jpg scan_box=486,1674,865,1766 size=700x170
2026-12-02 12:24:29 UTC  CROP  P28 P28_c02.jpg scan_box=861,1671,1432,1771 size=700x123
2026-12-02 12:24:29 UTC  CROP  P31 P31_c01.jpg scan_box=1156,2044,1672,2128 size=700x114
2026-12-02 12:24:29 UTC  CROP  P32 P32_c01.jpg scan_box=0,957,346,1326 size=656x700 on=page.jpg
2026-12-02 12:24:29 UTC  CROP  P33 P33_c01.jpg scan_box=65,957,318,1309 size=503x700
2026-12-02 12:26:14 UTC  READINGS  places=21 letters=34 seen_sha256=c41d04e43c6abd2c0154f9a94e921d6625fdf4f9c54dcdfb376de9fe05bef60b
2026-12-02 12:27:39 UTC  CROP  P14 P14_c03.jpg scan_box=1110,832,1235,900 size=700x381
2026-12-02 12:27:40 UTC  CROP  P14 P14_c04.jpg scan_box=363,936,474,1013 size=700x486
2026-12-02 12:27:40 UTC  CROP  P24 P24_c02.jpg scan_box=582,1410,1043,1493 size=700x126
2026-12-02 12:27:40 UTC  CROP  X01 X01_c01.jpg scan_box=1098,1098,1212,1177 size=700x485 on=G02
2026-12-02 12:27:40 UTC  CROP  X02 X02_c01.jpg scan_box=1219,1770,1331,1855 size=700x531 on=G04
2026-12-02 12:27:41 UTC  CROP  X03 X03_c01.jpg scan_box=836,1961,1041,2044 size=700x283 on=G04
2026-12-02 12:30:04 UTC  APPLY  places=21 changed=21 page_sha256=5b6025b322d93a470edd9bb695a1f692304ce07117b266fbbbc44b888ab34ffa answers_sha256=530345ab09ea0ebd4577ef5c5c62003238c74d37d985945147acd1d2bc778071 unknown_commands=0
2026-12-02 12:30:04 UTC  DONE  all conditions hold
2026-12-02 12:46:00 UTC  DONE  all conditions hold
```
