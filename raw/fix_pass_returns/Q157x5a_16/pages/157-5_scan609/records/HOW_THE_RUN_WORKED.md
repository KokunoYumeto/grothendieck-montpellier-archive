# How the run worked: Q157x5a_16_157-5_609

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_16_157-5_609

Page: cote 157-5, scan 609. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:05 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=28
2026-12-03 15:35:59 UTC  CROP  P01 P01_c01.jpg scan_box=1412,65,1515,160 size=700x646
2026-12-03 15:35:59 UTC  CROP  P02 P02_c01.jpg scan_box=387,257,544,337 size=700x357
2026-12-03 15:36:00 UTC  CROP  P03 P03_c01.jpg scan_box=813,316,963,408 size=700x429
2026-12-03 15:36:00 UTC  CROP  P04 P04_c01.jpg scan_box=233,383,485,551 size=700x467
2026-12-03 15:36:00 UTC  CROP  P10 P10_c01.jpg scan_box=395,665,511,745 size=700x483
2026-12-03 15:36:01 UTC  CROP  P12 P12_c01.jpg scan_box=1285,712,1532,795 size=700x235
2026-12-03 15:36:02 UTC  CROP  P13 P13_c01.jpg scan_box=568,848,687,945 size=700x571
2026-12-03 15:36:02 UTC  CROP  P18 P18_c01.jpg scan_box=1214,1192,1664,1312 size=700x187
2026-12-03 15:36:03 UTC  CROP  P19 P19_c01.jpg scan_box=731,1452,1135,1649 size=700x341
2026-12-03 15:36:03 UTC  CROP  P19 P19_c02.jpg scan_box=1151,1428,1616,1611 size=700x275
2026-12-03 15:36:04 UTC  CROP  P20 P20_c01.jpg scan_box=287,1644,646,1799 size=700x302
2026-12-03 15:36:04 UTC  CROP  P21 P21_c01.jpg scan_box=635,1811,948,1934 size=700x275
2026-12-03 15:36:05 UTC  CROP  P21 P21_c02.jpg scan_box=1137,1724,1560,1919 size=700x323
2026-12-03 15:36:05 UTC  CROP  P24 P24_c01.jpg scan_box=298,2137,568,2264 size=700x329
2026-12-03 15:36:05 UTC  CROP  P28 P28_c01.jpg scan_box=321,2279,614,2354 size=700x179
2026-12-03 15:36:06 UTC  CROP  P11 P11_c01.jpg scan_box=763,714,921,828 size=700x505 on=G02
2026-12-03 15:38:08 UTC  READINGS  places=13 letters=13 seen_sha256=56bd5af4ebc02773ecc48bed1858430f6ac1a1e47117b3d027d5dea67da44fb0
2026-12-03 15:38:59 UTC  CROP  P28 P28_c02.jpg scan_box=578,2271,787,2354 size=700x278
2026-12-03 15:38:59 UTC  CROP  X01 X01_c01.jpg scan_box=944,633,1029,697 size=700x527 on=G02
2026-12-03 15:39:00 UTC  CROP  X02 X02_c01.jpg scan_box=1529,955,1634,1014 size=700x393 on=G03
2026-12-03 15:42:39 UTC  APPLY  places=13 changed=11 page_sha256=b0d2768c781f7256b29fed9b77c43c0ae9f017ebdbb9502dddaf0c09c98083d5 answers_sha256=9898682f39a929736642446d5f8785af781c07f09f1d5412b7b028d516550316 unknown_commands=0
2026-12-03 15:42:39 UTC  DONE  all conditions hold
2026-12-03 15:43:11 UTC  DONE  all conditions hold
```
