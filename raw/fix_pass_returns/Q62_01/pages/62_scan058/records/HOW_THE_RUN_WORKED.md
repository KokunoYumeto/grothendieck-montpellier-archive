# How the run worked: Q62_01_62_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_01_62_058

Page: cote 62, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:50 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-02 11:49:33 UTC  CROP  P01 P01_c01.jpg scan_box=183,74,269,161 size=692x700
2026-12-02 11:49:33 UTC  CROP  P01 P01_c02.jpg scan_box=354,189,666,290 size=700x227
2026-12-02 11:49:33 UTC  CROP  P02 P02_c01.jpg scan_box=892,7,1219,217 size=700x450 on=page.jpg
2026-12-02 11:49:33 UTC  CROP  P02 P02_c02.jpg scan_box=782,290,926,391 size=700x491
2026-12-02 11:49:33 UTC  CROP  P03 P03_c01.jpg scan_box=825,448,991,558 size=700x464
2026-12-02 11:49:34 UTC  CROP  P04 P04_c01.jpg scan_box=532,568,594,638 size=620x700
2026-12-02 11:49:34 UTC  CROP  P05 P05_c01.jpg scan_box=390,687,672,776 size=700x221
2026-12-02 11:49:34 UTC  CROP  P06 P06_c01.jpg scan_box=462,927,608,1022 size=700x455
2026-12-02 11:49:34 UTC  CROP  P07 P07_c01.jpg scan_box=459,1035,637,1132 size=700x381
2026-12-02 11:49:34 UTC  CROP  P07 P07_c02.jpg scan_box=935,1035,1126,1160 size=700x458
2026-12-02 11:49:34 UTC  CROP  P10 P10_c01.jpg scan_box=604,1263,940,1379 size=700x242
2026-12-02 11:49:34 UTC  CROP  P13 P13_c01.jpg scan_box=1225,1661,1403,1740 size=700x311
2026-12-02 11:49:35 UTC  CROP  P14 P14_c01.jpg scan_box=752,1739,950,1820 size=700x286
2026-12-02 11:49:35 UTC  CROP  P15 P15_c01.jpg scan_box=980,1738,1274,1814 size=700x181
2026-12-02 11:49:35 UTC  CROP  P17 P17_c01.jpg scan_box=1029,1856,1449,1930 size=700x123
2026-12-02 11:49:35 UTC  CROP  P18 P18_c01.jpg scan_box=1391,896,1718,1045 size=700x319 on=G03
2026-12-02 11:50:18 UTC  CROP  P15 P15_c02.jpg scan_box=981,1738,1144,1826 size=700x378
2026-12-02 11:50:57 UTC  READINGS  places=13 letters=23 seen_sha256=18ed6f51d55f48458f429b236c74001b53660624b10dfeec42a6525036fb3e83
2026-12-02 11:52:34 UTC  CROP  P18 P18_c02.jpg scan_box=1459,940,1617,990 size=700x222 on=G03
2026-12-02 11:54:39 UTC  APPLY  places=13 changed=8 page_sha256=902b2d1f1aa7221f92cb3d8711466bfef0ea6d2cd24b3128734d5142cbcf3005 answers_sha256=33f2e04ec51c6ba8280e1a974a1bd1e322671d570bb3f852dcef49c32505f17a unknown_commands=0
2026-12-02 11:54:39 UTC  DONE  all conditions hold
2026-12-02 12:16:22 UTC  DONE  all conditions hold
```
