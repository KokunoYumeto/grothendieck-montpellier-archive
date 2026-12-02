# How the run worked: Q51_02_51_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_02_51_008

Page: cote 51, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:43 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=32
2026-12-02 09:04:22 UTC  CROP  P03 P03_c01.jpg scan_box=662,271,881,391 size=700x384
2026-12-02 09:04:22 UTC  CROP  P05 P05_c01.jpg scan_box=1315,434,1395,498 size=700x560
2026-12-02 09:04:22 UTC  CROP  P07 P07_c01.jpg scan_box=1267,542,1466,611 size=700x243
2026-12-02 09:04:22 UTC  CROP  P11 P11_c01.jpg scan_box=358,748,420,795 size=700x531
2026-12-02 09:04:22 UTC  CROP  P12 P12_c01.jpg scan_box=508,739,695,800 size=700x228
2026-12-02 09:04:23 UTC  CROP  P14 P14_c01.jpg scan_box=875,837,1173,896 size=700x139
2026-12-02 09:04:23 UTC  CROP  P15 P15_c01.jpg scan_box=1209,838,1263,900 size=610x700
2026-12-02 09:04:23 UTC  CROP  P17 P17_c01.jpg scan_box=1326,947,1421,993 size=700x339
2026-12-02 09:04:23 UTC  CROP  P18 P18_c01.jpg scan_box=375,1029,447,1087 size=700x564
2026-12-02 09:04:23 UTC  CROP  P19 P19_c01.jpg scan_box=510,1019,800,1106 size=700x210
2026-12-02 09:04:23 UTC  CROP  P21 P21_c01.jpg scan_box=917,1251,1247,1315 size=700x136
2026-12-02 09:04:23 UTC  CROP  P23 P23_c01.jpg scan_box=1255,1361,1399,1424 size=700x306
2026-12-02 09:04:24 UTC  CROP  P24 P24_c01.jpg scan_box=650,1549,693,1610 size=493x700
2026-12-02 09:04:24 UTC  CROP  P25 P25_c01.jpg scan_box=1283,1560,1392,1619 size=700x379
2026-12-02 09:04:24 UTC  CROP  P28 P28_c01.jpg scan_box=1137,1756,1402,1828 size=700x190
2026-12-02 09:04:24 UTC  CROP  P29 P29_c01.jpg scan_box=775,1944,847,2006 size=700x603
2026-12-02 09:04:24 UTC  CROP  P30 P30_c01.jpg scan_box=1123,1952,1234,2019 size=700x423
2026-12-02 09:04:25 UTC  CROP  P31 P31_c01.jpg scan_box=560,2047,646,2128 size=700x659
2026-12-02 09:05:06 UTC  CROP  P09 P09_c01.jpg scan_box=939,647,1033,703 size=700x417
2026-12-02 09:05:07 UTC  CROP  P13 P13_c01.jpg scan_box=720,751,1032,823 size=700x162
2026-12-02 09:05:07 UTC  CROP  P22 P22_c01.jpg scan_box=1287,1259,1429,1318 size=700x291
2026-12-02 09:05:07 UTC  CROP  P29 P29_c02.jpg scan_box=735,1956,808,2000 size=700x422
2026-12-02 09:05:52 UTC  READINGS  places=22 letters=43 seen_sha256=a34bf3b7f85198bfac9be73b64808f2b335c76afe90b50824493a9e2cc52a86b
2026-12-02 09:08:46 UTC  APPLY  places=22 changed=9 page_sha256=6892b5f6259095d0efaacd4f6de6548270e10b142aa9d5003534a4791cf278ea answers_sha256=bea342d087662a0749c0dd7cc11b4719b3fea40ef1414a0ec8852851e0f4c750 unknown_commands=0
2026-12-02 09:08:46 UTC  DONE  all conditions hold
2026-12-02 09:29:10 UTC  APPLY  places=22 changed=10 page_sha256=eacd266fb54da19f0899632b4ea1fb3e760e2099bb8e3ee95dca6e2cbd2539e4 answers_sha256=3632c8cc6c385598cf9037b1cd88903109c33cde5bc1c12b09ebf49005498068 unknown_commands=0
2026-12-02 09:29:10 UTC  DONE  all conditions hold
2026-12-02 09:39:04 UTC  APPLY  places=22 changed=10 page_sha256=eacd266fb54da19f0899632b4ea1fb3e760e2099bb8e3ee95dca6e2cbd2539e4 answers_sha256=08082b6929c3c61fc21ae889206885115e2938d227e4eae0862d15b4d5b3201b unknown_commands=0
2026-12-02 09:39:04 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
