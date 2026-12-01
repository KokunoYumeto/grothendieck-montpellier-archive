# How the run worked: FIXA98_78_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_084

Page: cote 78, scan 84. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:06:13 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=0
2026-12-01 11:07:06 UTC  CROP  P01 P01_c01.jpg scan_box=424,108,517,175 size=700x504
2026-12-01 11:07:07 UTC  CROP  P01 P01_c02.jpg scan_box=699,47,817,109 size=700x368
2026-12-01 11:07:10 UTC  CROP  P01 P01_c03.jpg scan_box=692,118,813,189 size=700x411
2026-12-01 11:07:11 UTC  CROP  P02 P02_c01.jpg scan_box=399,207,815,300 size=700x156 on=page.jpg
2026-12-01 11:07:12 UTC  CROP  P02 P02_c02.jpg scan_box=746,211,1102,316 size=700x206 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P03 P03_c01.jpg scan_box=327,287,591,403 size=700x308 on=page.jpg
2026-12-01 11:07:15 UTC  CROP  P03 P03_c02.jpg scan_box=319,375,611,523 size=700x355 on=page.jpg
2026-12-01 11:07:18 UTC  CROP  P03 P03_c03.jpg scan_box=315,535,591,699 size=700x416 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P04 P04_c01.jpg scan_box=399,731,894,899 size=700x238 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P05 P05_c01.jpg scan_box=492,934,584,1014 size=700x609
2026-12-01 11:07:21 UTC  CROP  P06 P06_c01.jpg scan_box=545,1062,632,1143 size=700x652
2026-12-01 11:07:23 UTC  CROP  P07 P07_c01.jpg scan_box=1233,1038,1585,1163 size=700x249 on=page.jpg
2026-12-01 11:07:25 UTC  CROP  P08 P08_c01.jpg scan_box=435,1254,747,1486 size=700x521 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P08 P08_c02.jpg scan_box=802,1230,1182,1494 size=700x486 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P08 P08_c03.jpg scan_box=1145,1346,1681,1502 size=700x204 on=page.jpg
2026-12-01 11:07:28 UTC  CROP  P10 P10_c01.jpg scan_box=726,1743,884,1830 size=700x385
2026-12-01 11:07:30 UTC  CROP  P11 P11_c01.jpg scan_box=857,1696,1080,1822 size=700x396
2026-12-01 11:07:38 UTC  CROP  P12 P12_c01.jpg scan_box=1068,1762,1303,1858 size=700x286
2026-12-01 11:07:39 UTC  CROP  P13 P13_c01.jpg scan_box=408,1869,591,1961 size=700x352
2026-12-01 11:09:38 UTC  READINGS  places=13 letters=23 seen_sha256=e67f3cd95c8dda753f65b61e4c7ab89cbf731cb90d47dbaa1e2f95b4cb15af2e
2026-12-01 15:06:33 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-01 15:07:46 UTC  READINGS  places=10 letters=18 seen_sha256=9a8f79e396867748b66b2f32f8e28974ba9311f757c377e7c69bc4827f8a12ba
2026-12-01 15:07:48 UTC  CROP  P05 P05_c02.jpg scan_box=668,933,763,1020 size=700x641
2026-12-01 15:07:50 UTC  CROP  P03 P03_c04.jpg scan_box=155,423,245,528 size=600x700
2026-12-01 15:07:52 UTC  CROP  P08 P08_c04.jpg scan_box=219,1254,344,1352 size=700x549
2026-12-01 15:07:54 UTC  CROP  P08 P08_c05.jpg scan_box=476,1382,621,1460 size=700x377
2026-12-01 15:09:21 UTC  APPLY  places=10 changed=4 page_sha256=386ca1ca6445f752a3254788eee058f6a3f453f31de21c75d76b97b03d6f7ba7 answers_sha256=4fc996e04810781e4e79989d3b72f1ffbd095fa6fc2dbd31ad81a2a8be56daef unknown_commands=0
2026-12-01 15:09:22 UTC  DONE  all conditions hold
2026-12-01 15:38:50 UTC  DONE  all conditions hold
```
