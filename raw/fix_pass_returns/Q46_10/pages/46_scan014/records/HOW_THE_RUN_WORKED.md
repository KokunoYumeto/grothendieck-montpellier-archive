# How the run worked: Q46_10_46_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_10_46_014

Page: cote 46, scan 14. Written by tools/done.py from out/progress.log, 2026-12-03 15:38:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:12 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-03 15:25:33 UTC  CROP  P01 P01_c01.jpg scan_box=1250,26,1681,206 size=700x292 on=page.jpg
2026-12-03 15:25:33 UTC  CROP  P02 P02_c01.jpg scan_box=917,187,1104,289 size=700x382
2026-12-03 15:25:33 UTC  CROP  P03 P03_c01.jpg scan_box=976,338,1160,447 size=700x415
2026-12-03 15:25:34 UTC  CROP  P03 P03_c02.jpg scan_box=960,457,1143,564 size=700x409
2026-12-03 15:25:34 UTC  CROP  P04 P04_c01.jpg scan_box=363,592,664,675 size=700x193
2026-12-03 15:25:34 UTC  CROP  P06 P06_c01.jpg scan_box=1191,666,1486,759 size=700x221
2026-12-03 15:25:35 UTC  CROP  P07 P07_c01.jpg scan_box=1484,687,1640,755 size=700x305
2026-12-03 15:25:35 UTC  CROP  P08 P08_c01.jpg scan_box=592,748,762,808 size=700x247
2026-12-03 15:25:36 UTC  CROP  P09 P09_c01.jpg scan_box=791,731,1005,808 size=700x252
2026-12-03 15:25:36 UTC  CROP  P10 P10_c01.jpg scan_box=372,832,938,897 size=700x80
2026-12-03 15:25:36 UTC  CROP  P11 P11_c01.jpg scan_box=619,880,921,1073 size=700x447
2026-12-03 15:25:36 UTC  CROP  P11 P11_c02.jpg scan_box=916,875,1238,1067 size=700x417
2026-12-03 15:25:37 UTC  CROP  P12 P12_c01.jpg scan_box=1380,1060,1635,1142 size=700x225
2026-12-03 15:25:37 UTC  CROP  P13 P13_c01.jpg scan_box=1051,1151,1660,1251 size=700x115
2026-12-03 15:25:37 UTC  CROP  P14 P14_c01.jpg scan_box=337,1284,918,1376 size=700x111
2026-12-03 15:25:38 UTC  CROP  P15 P15_c01.jpg scan_box=936,1276,1091,1375 size=700x447
2026-12-03 15:25:38 UTC  CROP  P16 P16_c01.jpg scan_box=1169,1513,1387,1587 size=700x238
2026-12-03 15:25:38 UTC  CROP  P18 P18_c01.jpg scan_box=1515,1869,1617,1956 size=700x597
2026-12-03 15:25:38 UTC  CROP  P19 P19_c01.jpg scan_box=961,1952,1116,2022 size=700x316
2026-12-03 15:25:39 UTC  CROP  P20 P20_c01.jpg scan_box=645,2021,1017,2132 size=700x209
2026-12-03 15:25:39 UTC  CROP  P20 P20_c02.jpg scan_box=1153,2017,1437,2132 size=700x283
2026-12-03 15:25:39 UTC  CROP  P21 P21_c01.jpg scan_box=1450,2039,1630,2113 size=700x288
2026-12-03 15:25:39 UTC  CROP  P23 P23_c01.jpg scan_box=80,1307,709,1525 size=700x243 on=page.jpg
2026-12-03 15:25:40 UTC  CROP  P23 P23_c02.jpg scan_box=209,1452,766,1902 size=700x566 on=page.jpg
2026-12-03 15:28:14 UTC  READINGS  places=18 letters=35 seen_sha256=75d9c025437e0efb6eafc09e76713df95e9bbba5d23fbb2ffaca7a9abb205e43
2026-12-03 15:30:00 UTC  CROP  X01 X01_c01.jpg scan_box=625,201,725,271 size=700x490 on=G01
2026-12-03 15:30:00 UTC  CROP  X02 X02_c01.jpg scan_box=1419,577,1550,661 size=700x449 on=G02
2026-12-03 15:33:43 UTC  APPLY  places=18 changed=9 page_sha256=4e77eb338156d8ebc7a34da0d48c9f00d956498c479078602b435be34fdce257 answers_sha256=ff26e3bab6cc356cc34a197baea44c34cafc5b1bbb31ffd0435a27364f21f09b unknown_commands=0
2026-12-03 15:33:43 UTC  DONE  all conditions hold
2026-12-03 15:34:33 UTC  APPLY  places=18 changed=9 page_sha256=4e77eb338156d8ebc7a34da0d48c9f00d956498c479078602b435be34fdce257 answers_sha256=cbb7185a03869194938f67d8c6d1c5e2ea8b1d466bf2deaae360e1f9a02e9218 unknown_commands=0
2026-12-03 15:34:33 UTC  DONE  all conditions hold
2026-12-03 15:38:15 UTC  DONE  all conditions hold
```
