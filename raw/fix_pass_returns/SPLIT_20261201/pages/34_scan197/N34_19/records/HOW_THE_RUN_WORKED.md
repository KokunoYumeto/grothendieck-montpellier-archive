# How the run worked: N34_19_34_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_19_34_197

Page: cote 34, scan 197. Written by tools/done.py from out/progress.log, 2026-12-01 18:26:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:42:16 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=18
2026-12-01 17:42:52 UTC  CROP  P01 P01_c01.jpg scan_box=656,158,780,283 size=694x700
2026-12-01 17:42:53 UTC  CROP  P02 P02_c01.jpg scan_box=1089,165,1159,221 size=700x560
2026-12-01 17:42:53 UTC  CROP  P03 P03_c01.jpg scan_box=1449,153,1544,244 size=700x671
2026-12-01 17:42:54 UTC  CROP  P05 P05_c01.jpg scan_box=760,361,1092,452 size=700x192
2026-12-01 17:42:55 UTC  CROP  P06 P06_c01.jpg scan_box=928,462,1092,538 size=700x324
2026-12-01 17:42:55 UTC  CROP  P08 P08_c01.jpg scan_box=426,589,610,667 size=700x297
2026-12-01 17:42:57 UTC  CROP  P09 P09_c01.jpg scan_box=929,709,1159,800 size=700x277
2026-12-01 17:42:59 UTC  CROP  P14 P14_c01.jpg scan_box=768,958,939,1037 size=700x323
2026-12-01 17:43:00 UTC  CROP  P15 P15_c01.jpg scan_box=541,1030,623,1085 size=700x470
2026-12-01 17:43:01 UTC  CROP  P17 P17_c01.jpg scan_box=907,1088,1118,1166 size=700x259
2026-12-01 17:43:01 UTC  CROP  P21 P21_c01.jpg scan_box=1246,1274,1555,1367 size=700x211
2026-12-01 17:43:02 UTC  CROP  P22 P22_c01.jpg scan_box=521,1460,619,1532 size=700x514
2026-12-01 17:43:02 UTC  CROP  P30 P30_c01.jpg scan_box=568,1899,678,2043 size=535x700
2026-12-01 17:43:03 UTC  CROP  P30 P30_c02.jpg scan_box=811,1878,1079,1990 size=700x293
2026-12-01 17:43:03 UTC  CROP  P31 P31_c01.jpg scan_box=1384,1880,1630,1963 size=700x236
2026-12-01 17:43:04 UTC  CROP  P32 P32_c01.jpg scan_box=439,2014,613,2081 size=700x270
2026-12-01 17:43:55 UTC  READINGS  places=15 letters=27 seen_sha256=c13f6d2d154c0a7161ef06cd7cf47e9cb709f3b96217563b786f9a37b38c29c1
2026-12-01 17:44:49 UTC  CROP  P31 P31_c02.jpg scan_box=1502,1898,1628,1948 size=700x278
2026-12-01 17:46:08 UTC  APPLY  places=15 changed=12 page_sha256=315eede0072ac2bc29c30356a80144b95f2facfdaced20d85305b01bf25ffdd6 answers_sha256=4bcd33f46aec39552c4b196db5bee1605aaa93bf7d0765332ac8ae27f0a28d77 unknown_commands=0
2026-12-01 17:46:09 UTC  DONE  all conditions hold
2026-12-01 18:03:08 UTC  APPLY  places=15 changed=12 page_sha256=315eede0072ac2bc29c30356a80144b95f2facfdaced20d85305b01bf25ffdd6 answers_sha256=3a5b8e41f75d68e3b4f3be5ecb4e46ce9a2ef8ad2d39303f10a68d6a8e483d2f unknown_commands=0
2026-12-01 18:03:09 UTC  DONE  all conditions hold
2026-12-01 18:26:44 UTC  DONE  all conditions hold
```
