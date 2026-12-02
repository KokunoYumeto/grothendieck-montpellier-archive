# How the run worked: Q18_02_18_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_02_18_049

Page: cote 18, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:32 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=31
2026-12-02 12:54:56 UTC  CROP  P01 P01_c01.jpg scan_box=966,115,1078,183 size=700x425
2026-12-02 12:54:56 UTC  CROP  P02 P02_c01.jpg scan_box=328,221,413,283 size=700x511
2026-12-02 12:54:57 UTC  CROP  P03 P03_c01.jpg scan_box=1104,216,1315,302 size=700x285
2026-12-02 12:54:57 UTC  CROP  P05 P05_c01.jpg scan_box=1181,342,1355,411 size=700x278
2026-12-02 12:54:57 UTC  CROP  P06 P06_c01.jpg scan_box=851,435,1362,530 size=700x130
2026-12-02 12:54:58 UTC  CROP  P08 P08_c01.jpg scan_box=699,561,943,627 size=700x189
2026-12-02 12:54:58 UTC  CROP  P09 P09_c01.jpg scan_box=243,677,336,747 size=700x527 on=G02
2026-12-02 12:54:58 UTC  CROP  P12 P12_c01.jpg scan_box=1226,628,1545,725 size=700x213
2026-12-02 12:54:59 UTC  CROP  P14 P14_c01.jpg scan_box=977,796,1239,866 size=700x187
2026-12-02 12:54:59 UTC  CROP  P16 P16_c01.jpg scan_box=1072,907,1290,1010 size=700x331
2026-12-02 12:54:59 UTC  CROP  P16 P16_c02.jpg scan_box=1411,911,1564,1006 size=700x435
2026-12-02 12:54:59 UTC  CROP  P17 P17_c01.jpg scan_box=417,1034,490,1103 size=700x662
2026-12-02 12:54:59 UTC  CROP  P21 P21_c01.jpg scan_box=1348,1048,1485,1115 size=700x342
2026-12-02 12:55:00 UTC  CROP  P22 P22_c01.jpg scan_box=922,1294,1026,1342 size=700x323
2026-12-02 12:55:00 UTC  CROP  P23 P23_c01.jpg scan_box=238,1385,1261,1483 size=700x67
2026-12-02 12:55:00 UTC  CROP  P25 P25_c01.jpg scan_box=631,1590,779,1664 size=700x350
2026-12-02 12:55:00 UTC  CROP  P26 P26_c01.jpg scan_box=240,1684,485,1763 size=700x226
2026-12-02 12:55:01 UTC  CROP  P28 P28_c01.jpg scan_box=805,1692,933,1766 size=700x405
2026-12-02 12:55:01 UTC  CROP  P29 P29_c01.jpg scan_box=386,1795,464,1872 size=700x691
2026-12-02 12:55:01 UTC  CROP  P31 P31_c01.jpg scan_box=488,1996,898,2060 size=700x109
2026-12-02 12:55:02 UTC  CROP  P31 P31_c02.jpg scan_box=932,2046,1659,2129 size=700x80
2026-12-02 12:55:02 UTC  CROP  P32 P32_c01.jpg scan_box=15,1109,243,1336 size=700x697 on=G03
2026-12-02 12:55:02 UTC  CROP  X01 X01_c01.jpg scan_box=1020,1022,1228,1111 size=700x300 on=G03
2026-12-02 12:56:37 UTC  READINGS  places=26 letters=52 seen_sha256=cee61395fee9738b2f4aaf45a2ac7dba719f8d85607e8571605d92e689037041
2026-12-02 12:57:34 UTC  CROP  P31 P31_c03.jpg scan_box=471,1873,992,2003 size=700x175
2026-12-02 12:57:35 UTC  CROP  P31 P31_c04.jpg scan_box=609,2004,755,2055 size=700x245
2026-12-02 12:57:35 UTC  CROP  P23 P23_c02.jpg scan_box=1262,1280,1578,1355 size=700x166
2026-12-02 12:57:35 UTC  CROP  P23 P23_c03.jpg scan_box=1081,1374,1274,1472 size=700x355
2026-12-02 13:00:00 UTC  APPLY  places=26 changed=8 page_sha256=4713d625f9ab0a803c274c05bf6d2a743564a93baeb4ef865fa392373d20520d answers_sha256=88391e1c780d69a162f0641da4cbf204f7fb395f0ce67971a4dfc8e46d35e45e unknown_commands=0
2026-12-02 13:00:01 UTC  DONE  all conditions hold
2026-12-02 13:10:08 UTC  DONE  all conditions hold
```
