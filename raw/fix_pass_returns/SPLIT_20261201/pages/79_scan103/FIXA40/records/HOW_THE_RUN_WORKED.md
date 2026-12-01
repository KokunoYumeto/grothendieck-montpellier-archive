# How the run worked: FIXA40_79_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA40_79_103

Page: cote 79, scan 103. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:05:32 UTC  PLACES  places=12 pictures=8 his=0 placed_by_map=0
2026-12-01 11:06:41 UTC  CROP  P01 P01_c01.jpg scan_box=271,51,376,144 size=700x620
2026-12-01 11:06:43 UTC  CROP  P02 P02_c01.jpg scan_box=678,58,997,157 size=700x217
2026-12-01 11:06:45 UTC  CROP  P03 P03_c01.jpg scan_box=879,395,1194,509 size=700x253
2026-12-01 11:06:46 UTC  CROP  P05 P05_c01.jpg scan_box=278,577,902,785 size=700x233
2026-12-01 11:06:48 UTC  CROP  P06 P06_c01.jpg scan_box=848,901,1113,1003 size=700x269
2026-12-01 11:06:49 UTC  CROP  P09 P09_c01.jpg scan_box=284,1535,401,1629 size=700x562 on=G06
2026-12-01 11:06:51 UTC  CROP  P11 P11_c01.jpg scan_box=603,2001,954,2135 size=700x267
2026-12-01 11:07:59 UTC  CROP  P03 P03_c02.jpg scan_box=968,424,1142,498 size=700x298
2026-12-01 11:08:00 UTC  CROP  P05 P05_c02.jpg scan_box=1095,579,1671,706 size=700x154
2026-12-01 11:08:08 UTC  CROP  P08 P08_c01.jpg scan_box=238,1225,513,1369 size=700x367 on=page.jpg
2026-12-01 11:08:10 UTC  CROP  P08 P08_c02.jpg scan_box=875,1269,1054,1393 size=700x485 on=page.jpg
2026-12-01 11:08:11 UTC  CROP  P08 P08_c03.jpg scan_box=1169,1233,1663,1405 size=700x244 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P10 P10_c01.jpg scan_box=47,1476,402,1600 size=700x245 on=page.jpg
2026-12-01 11:08:13 UTC  CROP  P11 P11_c02.jpg scan_box=843,2005,969,2108 size=700x572
2026-12-01 11:08:14 UTC  CROP  P07 P07_c01.jpg scan_box=198,1110,310,1246 size=576x700 on=page.jpg
2026-12-01 11:08:15 UTC  CROP  P12 P12_c01.jpg scan_box=1396,2186,1604,2271 size=700x286
2026-12-01 11:08:42 UTC  CROP  P04 P04_c01.jpg scan_box=526,511,663,589 size=700x399
2026-12-01 11:08:44 UTC  CROP  P07 P07_c02.jpg scan_box=790,1120,926,1212 size=700x474
2026-12-01 11:08:45 UTC  CROP  P10 P10_c02.jpg scan_box=258,1841,428,1921 size=700x329 on=G07
2026-12-01 11:08:53 UTC  CROP  P11 P11_c03.jpg scan_box=811,2073,1305,2200 size=700x180 on=G08
2026-12-01 15:05:55 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=9
2026-12-01 15:06:47 UTC  READINGS  places=9 letters=17 seen_sha256=5801f6adfef21a100b98fe13e312b523ca483d4532238f2b9fe08a7179e629a0
2026-12-01 15:08:19 UTC  APPLY  places=9 changed=6 page_sha256=5d26d11005c4108075cd10204b8abd69b14f3f754418ea3a29d0ec8f3114797a answers_sha256=9b1eebfe9e819d8f2d95c4e7e8e201bf3179997d132e2c1cdda719d3af41c12a unknown_commands=0
2026-12-01 15:08:36 UTC  DONE  all conditions hold
2026-12-01 15:46:25 UTC  DONE  all conditions hold
```
