# How the run worked: Q122_03_122_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_03_122_028

Page: cote 122, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:32 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=11
2026-12-02 11:51:12 UTC  CROP  P01 P01_c01.jpg scan_box=656,123,732,206 size=641x700
2026-12-02 11:51:12 UTC  CROP  P01 P01_c02.jpg scan_box=903,125,1039,221 size=700x494
2026-12-02 11:51:12 UTC  CROP  P01 P01_c03.jpg scan_box=1440,153,1575,227 size=700x384
2026-12-02 11:51:12 UTC  CROP  P02 P02_c01.jpg scan_box=719,364,837,466 size=700x605
2026-12-02 11:51:12 UTC  CROP  P03 P03_c01.jpg scan_box=1072,718,1155,781 size=700x531
2026-12-02 11:51:12 UTC  CROP  P04 P04_c01.jpg scan_box=1272,920,1428,970 size=700x224 on=G04
2026-12-02 11:51:13 UTC  CROP  P04 P04_c02.jpg scan_box=1304,989,1472,1041 size=700x217 on=G04
2026-12-02 11:51:13 UTC  CROP  P05 P05_c01.jpg scan_box=594,1156,1129,1226 size=700x92 on=G04
2026-12-02 11:51:13 UTC  CROP  P06 P06_c01.jpg scan_box=477,1210,1106,1289 size=700x88 on=G04
2026-12-02 11:51:13 UTC  CROP  P07 P07_c01.jpg scan_box=452,1336,952,1466 size=700x182 on=page.jpg
2026-12-02 11:51:13 UTC  CROP  P07 P07_c02.jpg scan_box=1309,1316,1545,1485 size=700x501 on=page.jpg
2026-12-02 11:51:13 UTC  CROP  P09 P09_c01.jpg scan_box=814,1670,1084,1765 size=700x246
2026-12-02 11:51:14 UTC  CROP  P11 P11_c01.jpg scan_box=408,2044,564,2118 size=700x332
2026-12-02 11:51:14 UTC  CROP  P12 P12_c01.jpg scan_box=785,230,1104,361 size=700x287 on=G01
2026-12-02 11:51:14 UTC  CROP  P13 P13_c01.jpg scan_box=1183,251,1545,454 size=700x393 on=G01
2026-12-02 11:51:14 UTC  CROP  P14 P14_c01.jpg scan_box=1281,403,1701,681 size=700x463 on=G02
2026-12-02 11:51:14 UTC  CROP  P15 P15_c01.jpg scan_box=259,425,423,480 size=700x235 on=G02
2026-12-02 11:51:14 UTC  CROP  P16 P16_c01.jpg scan_box=13,487,436,606 size=700x197 on=G02
2026-12-02 11:51:15 UTC  CROP  P16 P16_c02.jpg scan_box=15,596,434,739 size=700x239 on=G02
2026-12-02 11:52:43 UTC  CROP  P07 P07_c03.jpg scan_box=479,1355,629,1462 size=700x499 on=page.jpg
2026-12-02 11:53:22 UTC  READINGS  places=14 letters=27 seen_sha256=194d006758107711eb7f5685491de5427400f1a05e0392bdb9e577b2cf62c912
2026-12-02 11:57:13 UTC  APPLY  places=14 changed=9 page_sha256=d2bc1d3761ccb71f4e01e87e81c9246b8aa63e84b8969707ac46ac4b270cb964 answers_sha256=0858f75f28c30fbd99a6cda7ec247084e2f19f1f7133346f7d375cdc409bb9ae unknown_commands=3
2026-12-02 11:57:13 UTC  DONE  all conditions hold
2026-12-02 11:59:07 UTC  APPLY  places=14 changed=9 page_sha256=75923156535ea26feeab7d4b0c0d3be8a2418ecb13e3ea03504f5922f2ab6dc4 answers_sha256=abd18d5afd6fe2fb7c6e6425f3543d1928dc2e906580e4c81cb0f7c4e986ed42 unknown_commands=0
2026-12-02 11:59:07 UTC  DONE  all conditions hold
2026-12-02 12:24:26 UTC  APPLY  places=14 changed=9 page_sha256=75923156535ea26feeab7d4b0c0d3be8a2418ecb13e3ea03504f5922f2ab6dc4 answers_sha256=aae55898acef494f346ba5581c6f6d8bf11a8709f7baaeb5ee025a11d9b4a7c3 unknown_commands=0
2026-12-02 12:24:26 UTC  DONE  all conditions hold
2026-12-02 12:25:25 UTC  DONE  all conditions hold
```
