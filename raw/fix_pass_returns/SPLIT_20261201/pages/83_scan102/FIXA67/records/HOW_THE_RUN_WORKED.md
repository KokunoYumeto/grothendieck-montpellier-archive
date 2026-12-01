# How the run worked: FIXA67_83_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA67_83_102

Page: cote 83, scan 102. Written by tools/done.py from out/progress.log, 2026-12-01 15:29:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:08:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=8
2026-12-01 15:08:24 UTC  CROP  P01 P01_c01.jpg scan_box=1093,50,1460,179 size=700x246
2026-12-01 15:08:25 UTC  CROP  P03 P03_c01.jpg scan_box=450,270,575,351 size=700x454
2026-12-01 15:08:25 UTC  CROP  P06 P06_c01.jpg scan_box=840,930,1096,1092 size=700x443
2026-12-01 15:08:25 UTC  CROP  P06 P06_c02.jpg scan_box=330,997,708,1104 size=700x198
2026-12-01 15:08:25 UTC  CROP  P08 P08_c01.jpg scan_box=770,1218,869,1314 size=700x679
2026-12-01 15:08:25 UTC  CROP  P09 P09_c01.jpg scan_box=981,1409,1123,1492 size=700x409
2026-12-01 15:08:25 UTC  CROP  P11 P11_c01.jpg scan_box=262,1789,796,1910 size=700x159
2026-12-01 15:08:25 UTC  CROP  P12 P12_c01.jpg scan_box=816,1983,982,2102 size=700x502
2026-12-01 15:08:25 UTC  CROP  P13 P13_c01.jpg scan_box=1048,2173,1136,2241 size=700x541
2026-12-01 15:08:25 UTC  CROP  P14 P14_c01.jpg scan_box=1200,1942,1631,2088 size=700x237 on=G03
2026-12-01 15:08:25 UTC  CROP  P14 P14_c02.jpg scan_box=1289,2059,1631,2144 size=700x174 on=G03
2026-12-01 15:08:25 UTC  CROP  P14 P14_c03.jpg scan_box=1199,2129,1660,2333 size=700x310 on=G03
2026-12-01 15:08:55 UTC  CROP  P14 P14_c04.jpg scan_box=1549,1957,1678,2088 size=689x700 on=G03
2026-12-01 15:08:55 UTC  CROP  P14 P14_c05.jpg scan_box=1169,1945,1656,2312 size=700x528 on=page.jpg
2026-12-01 15:08:55 UTC  CROP  P12 P12_c02.jpg scan_box=549,1989,805,2119 size=700x355
2026-12-01 15:08:56 UTC  CROP  P09 P09_c02.jpg scan_box=228,1439,966,1543 size=700x99
2026-12-01 15:08:56 UTC  CROP  P11 P11_c02.jpg scan_box=266,1784,878,1895 size=700x127
2026-12-01 15:08:56 UTC  CROP  P08 P08_c02.jpg scan_box=606,1229,1123,1334 size=700x142
2026-12-01 15:09:16 UTC  READINGS  places=9 letters=16 seen_sha256=c58d72f993ec277d146d0d71db80d7cd62d737bc3869bdd0f1646a2fd534d228
2026-12-01 15:10:14 UTC  APPLY-STOPPED  rows P12 and P14 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 15:10:31 UTC  APPLY-STOPPED  rows P12 and P14 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-01 15:10:32 UTC  APPLY  places=9 changed=3 page_sha256=9f520b3575215a6d722eb3452036b1be79514b2b7bb0eb97a87c559e10dc3cb1 answers_sha256=68966ffb634f21670faea18ee9387c8f94f4afec5bc863448d0d5a821905ae90 unknown_commands=0
2026-12-01 15:10:33 UTC  DONE  all conditions hold
2026-12-01 15:29:56 UTC  DONE  all conditions hold
```
