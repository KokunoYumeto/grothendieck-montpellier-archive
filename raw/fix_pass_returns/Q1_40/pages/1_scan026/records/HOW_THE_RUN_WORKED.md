# How the run worked: Q1_40_1_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_40_1_026

Page: cote 1, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:25:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:24 UTC  PLACES  places=33 pictures=6 his=5 placed_by_map=34
2026-12-02 09:03:44 UTC  CROP  P01 P01_c01.jpg scan_box=582,117,1253,235 size=700x123
2026-12-02 09:03:44 UTC  CROP  P02 P02_c01.jpg scan_box=774,235,1002,295 size=700x184
2026-12-02 09:03:44 UTC  CROP  P03 P03_c01.jpg scan_box=1074,218,1704,356 size=700x153
2026-12-02 09:03:44 UTC  CROP  P04 P04_c01.jpg scan_box=311,295,466,361 size=700x298
2026-12-02 09:03:44 UTC  CROP  P05 P05_c01.jpg scan_box=525,299,693,362 size=700x262
2026-12-02 09:03:45 UTC  CROP  P06 P06_c01.jpg scan_box=206,394,712,518 size=700x172
2026-12-02 09:03:45 UTC  CROP  P07 P07_c01.jpg scan_box=264,524,883,621 size=700x110
2026-12-02 09:03:45 UTC  CROP  P08 P08_c01.jpg scan_box=316,612,588,700 size=700x226
2026-12-02 09:03:45 UTC  CROP  P10 P10_c01.jpg scan_box=1395,617,1743,714 size=700x195
2026-12-02 09:03:45 UTC  CROP  P11 P11_c01.jpg scan_box=317,661,1182,766 size=700x85
2026-12-02 09:03:45 UTC  CROP  P12 P12_c01.jpg scan_box=446,746,1045,858 size=700x131
2026-12-02 09:03:46 UTC  CROP  P13 P13_c01.jpg scan_box=612,808,1084,910 size=700x151
2026-12-02 09:03:46 UTC  CROP  P14 P14_c01.jpg scan_box=1105,815,1552,927 size=700x175
2026-12-02 09:03:46 UTC  CROP  P15 P15_c01.jpg scan_box=1288,902,1678,995 size=700x167
2026-12-02 09:03:46 UTC  CROP  P16 P16_c01.jpg scan_box=644,1164,1002,1252 size=700x172
2026-12-02 09:03:46 UTC  CROP  P18 P18_c01.jpg scan_box=295,1353,600,1450 size=700x223
2026-12-02 09:03:47 UTC  CROP  P19 P19_c01.jpg scan_box=1180,1474,1513,1574 size=700x210
2026-12-02 09:03:47 UTC  CROP  P21 P21_c01.jpg scan_box=532,1683,636,1851 size=433x700
2026-12-02 09:03:47 UTC  CROP  P24 P24_c01.jpg scan_box=1237,2044,1485,2147 size=700x291
2026-12-02 09:03:47 UTC  CROP  P25 P25_c01.jpg scan_box=1479,2053,1675,2135 size=700x293
2026-12-02 09:03:47 UTC  CROP  P26 P26_c01.jpg scan_box=773,2114,990,2203 size=700x287
2026-12-02 09:03:48 UTC  CROP  P27 P27_c01.jpg scan_box=1363,2127,1692,2222 size=700x202
2026-12-02 09:03:48 UTC  CROP  P28 P28_c01.jpg scan_box=981,2203,1128,2319 size=700x552
2026-12-02 09:03:48 UTC  CROP  P29 P29_c01.jpg scan_box=1297,2202,1513,2286 size=700x272
2026-12-02 09:03:48 UTC  CROP  P30 P30_c01.jpg scan_box=1519,2323,1709,2399 size=700x280
2026-12-02 09:03:48 UTC  CROP  P31 P31_c01.jpg scan_box=593,2383,1194,2490 size=700x125
2026-12-02 09:03:49 UTC  CROP  P32 P32_c01.jpg scan_box=469,2512,640,2573 size=700x250
2026-12-02 09:03:49 UTC  CROP  P33 P33_c01.jpg scan_box=737,2509,1165,2578 size=700x113
2026-12-02 09:03:49 UTC  CROP  P34 P34_c01.jpg scan_box=1426,2503,1731,2590 size=700x200
2026-12-02 09:05:30 UTC  READINGS  places=33 letters=66 seen_sha256=fe3de0e1e38e32717570febe076f420dbf283e861d4d4dae15b26a950a327dee
2026-12-02 09:07:18 UTC  CROP  P01 P01_c02.jpg scan_box=206,51,456,171 size=700x336
2026-12-02 09:07:18 UTC  CROP  P21 P21_c02.jpg scan_box=276,1694,385,1801 size=700x687
2026-12-02 09:07:19 UTC  CROP  P29 P29_c02.jpg scan_box=1510,2198,1707,2278 size=700x284
2026-12-02 09:07:19 UTC  CROP  X01 X01_c01.jpg scan_box=788,2317,1376,2403 size=700x102 on=G05
2026-12-02 09:07:19 UTC  CROP  P33 P33_c02.jpg scan_box=921,2503,1328,2577 size=700x127
2026-12-02 09:07:19 UTC  CROP  P34 P34_c02.jpg scan_box=1360,2498,1730,2582 size=700x159
2026-12-02 09:07:19 UTC  CROP  X02 X02_c01.jpg scan_box=586,2505,753,2580 size=700x314 on=G06
2026-12-02 09:07:19 UTC  CROP  X03 X03_c01.jpg scan_box=1147,2495,1303,2563 size=700x305 on=G06
2026-12-02 09:07:20 UTC  CROP  P11 P11_c02.jpg scan_box=844,666,1276,738 size=700x117
2026-12-02 09:12:58 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 3 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:13:48 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 09:14:27 UTC  APPLY  places=33 changed=21 page_sha256=014a6ca2492e99456d2a69857a9464f15e03b135cac399fed2c80a29f550d6f0 answers_sha256=9ccc997f908e2834bcc95b367d0ceeb6933cbdaeb3f9127d918be935f38afec2 unknown_commands=0
2026-12-02 09:14:27 UTC  DONE  all conditions hold
2026-12-02 09:25:30 UTC  DONE  all conditions hold
```
