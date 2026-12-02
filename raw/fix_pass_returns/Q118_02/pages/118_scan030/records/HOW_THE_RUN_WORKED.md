# How the run worked: Q118_02_118_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_02_118_030

Page: cote 118, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:32 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=22
2026-12-02 09:17:57 UTC  CROP  P02 P02_c01.jpg scan_box=680,173,813,249 size=700x400
2026-12-02 09:17:57 UTC  CROP  P04 P04_c01.jpg scan_box=253,354,477,441 size=700x272
2026-12-02 09:17:57 UTC  CROP  P05 P05_c01.jpg scan_box=404,414,1044,554 size=700x153
2026-12-02 09:17:58 UTC  CROP  P05 P05_c02.jpg scan_box=1122,384,1678,560 size=700x222
2026-12-02 09:17:58 UTC  CROP  P06 P06_c01.jpg scan_box=981,679,1625,800 size=700x132
2026-12-02 09:17:58 UTC  CROP  P07 P07_c01.jpg scan_box=238,1093,384,1157 size=700x307
2026-12-02 09:17:58 UTC  CROP  P08 P08_c01.jpg scan_box=1122,1026,1384,1136 size=700x294
2026-12-02 09:17:58 UTC  CROP  P09 P09_c01.jpg scan_box=698,1143,824,1268 size=700x694
2026-12-02 09:17:58 UTC  CROP  P10 P10_c01.jpg scan_box=1385,1229,1557,1311 size=700x334
2026-12-02 09:17:58 UTC  CROP  P10 P10_c02.jpg scan_box=239,1376,447,1473 size=700x326
2026-12-02 09:17:59 UTC  CROP  P11 P11_c01.jpg scan_box=1217,1320,1382,1408 size=700x373
2026-12-02 09:17:59 UTC  CROP  P14 P14_c01.jpg scan_box=1222,1523,1375,1639 size=700x531
2026-12-02 09:17:59 UTC  CROP  P15 P15_c01.jpg scan_box=252,1712,555,1877 size=700x381
2026-12-02 09:17:59 UTC  CROP  P16 P16_c01.jpg scan_box=1188,1642,1517,1802 size=700x340
2026-12-02 09:17:59 UTC  CROP  P17 P17_c01.jpg scan_box=259,1853,480,1952 size=700x314
2026-12-02 09:17:59 UTC  CROP  P19 P19_c01.jpg scan_box=1106,1809,1409,1927 size=700x273
2026-12-02 09:17:59 UTC  CROP  P20 P20_c01.jpg scan_box=1303,1917,1579,2028 size=700x282
2026-12-02 09:18:00 UTC  CROP  P21 P21_c01.jpg scan_box=692,1986,1420,2116 size=700x125
2026-12-02 09:18:00 UTC  CROP  P22 P22_c01.jpg scan_box=309,2106,632,2202 size=700x208
2026-12-02 09:18:29 UTC  CROP  P23 P23_c01.jpg scan_box=1213,43,1720,208 size=700x228 on=page.jpg
2026-12-02 09:18:30 UTC  CROP  P24 P24_c01.jpg scan_box=55,2095,216,2207 size=700x487 on=page.jpg
2026-12-02 09:18:30 UTC  CROP  X01 X01_c01.jpg scan_box=1403,1020,1500,1101 size=700x585 on=G03
2026-12-02 09:19:46 UTC  READINGS  places=20 letters=39 seen_sha256=0035d4d0f1d8c4d089af9fc4f1e42e75c38efb20947b063530fa11edfb66c964
2026-12-02 09:21:48 UTC  CROP  X02 X02_c01.jpg scan_box=295,2053,396,2114 size=700x423 on=G04
2026-12-02 09:23:41 UTC  APPLY  places=20 changed=12 page_sha256=fa4d3d98780b2c41b0e873baf090d7d0c772ddf5cc064476e415e77fb3867e0b answers_sha256=39d9ff41fba3b5e25958b8748837d57237617765834a48247d369f706bdd3bd2 unknown_commands=1
2026-12-02 09:23:41 UTC  DONE  all conditions hold
2026-12-02 09:24:55 UTC  APPLY  places=20 changed=12 page_sha256=6d07be875b0a775d0a5034925945fb182b72a5025434aaa355336cc25ca0f214 answers_sha256=c2a0dafdb2974e247610e365156eacccc76dd1dfc55e9eae303fea0a23152c23 unknown_commands=0
2026-12-02 09:24:55 UTC  DONE  all conditions hold
2026-12-02 09:24:56 UTC  DONE  all conditions hold
```
