# How the run worked: Q7_50_7_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_50_7_049

Page: cote 7, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:34:30 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=24
2026-12-02 11:35:37 UTC  CROP  P01 P01_c01.jpg scan_box=954,33,1361,180 size=700x253
2026-12-02 11:35:37 UTC  CROP  P02 P02_c01.jpg scan_box=207,222,434,338 size=700x358
2026-12-02 11:35:37 UTC  CROP  P03 P03_c01.jpg scan_box=1328,234,1477,330 size=700x451
2026-12-02 11:35:37 UTC  CROP  P04 P04_c01.jpg scan_box=1461,214,1632,324 size=700x450
2026-12-02 11:35:38 UTC  CROP  P05 P05_c01.jpg scan_box=338,330,504,462 size=700x557
2026-12-02 11:35:38 UTC  CROP  P06 P06_c01.jpg scan_box=803,331,959,430 size=700x444
2026-12-02 11:35:38 UTC  CROP  P08 P08_c01.jpg scan_box=665,553,880,650 size=700x316
2026-12-02 11:35:38 UTC  CROP  P09 P09_c01.jpg scan_box=1201,546,1631,653 size=700x174
2026-12-02 11:35:38 UTC  CROP  P09 P09_c02.jpg scan_box=1387,469,1678,569 size=700x241
2026-12-02 11:35:38 UTC  CROP  P10 P10_c01.jpg scan_box=1358,664,1530,728 size=700x260
2026-12-02 11:35:39 UTC  CROP  P12 P12_c01.jpg scan_box=276,1117,744,1239 size=700x182
2026-12-02 11:35:39 UTC  CROP  P13 P13_c01.jpg scan_box=847,1099,955,1194 size=700x616
2026-12-02 11:35:39 UTC  CROP  P13 P13_c02.jpg scan_box=1022,1087,1430,1218 size=700x225
2026-12-02 11:35:39 UTC  CROP  P14 P14_c01.jpg scan_box=258,1268,559,1388 size=700x279
2026-12-02 11:35:39 UTC  CROP  P15 P15_c01.jpg scan_box=564,1250,684,1357 size=700x624
2026-12-02 11:35:39 UTC  CROP  P17 P17_c01.jpg scan_box=635,1346,929,1479 size=700x317
2026-12-02 11:35:39 UTC  CROP  P17 P17_c02.jpg scan_box=931,1338,1212,1464 size=700x314
2026-12-02 11:35:40 UTC  CROP  P18 P18_c01.jpg scan_box=840,807,1646,893 size=700x75
2026-12-02 11:35:40 UTC  CROP  P19 P19_c01.jpg scan_box=1209,1567,1362,1643 size=700x348
2026-12-02 11:35:40 UTC  CROP  P20 P20_c01.jpg scan_box=398,1633,1097,1771 size=700x138
2026-12-02 11:35:40 UTC  CROP  P22 P22_c01.jpg scan_box=555,1873,813,1996 size=700x334
2026-12-02 11:35:40 UTC  CROP  P22 P22_c02.jpg scan_box=829,1873,1078,1991 size=700x332
2026-12-02 11:35:40 UTC  CROP  P24 P24_c01.jpg scan_box=1224,1990,1573,2108 size=700x237
2026-12-02 11:36:46 UTC  CROP  P18 P18_c02.jpg scan_box=755,1488,1435,1586 size=700x101 on=G04
2026-12-02 11:36:46 UTC  CROP  P22 P22_c03.jpg scan_box=878,1887,930,1949 size=587x700
2026-12-02 11:36:47 UTC  CROP  P01 P01_c02.jpg scan_box=1170,41,1260,102 size=700x474
2026-12-02 11:38:17 UTC  READINGS  places=23 letters=46 seen_sha256=b4cffa6a8373a84974fcd1cecef1766b0da3f37d44ed4af2eb7da34455aa099e
2026-12-02 11:40:01 UTC  CROP  P20 P20_c02.jpg scan_box=403,1660,798,1740 size=700x142
2026-12-02 11:40:02 UTC  CROP  X01 X01_c01.jpg scan_box=950,1431,1628,1568 size=700x141 on=G03
2026-12-02 11:42:23 UTC  APPLY  places=23 changed=9 page_sha256=b29cbe4b57d056b3bdcf36b209e6ebfdc653429495743704887ca99813801b73 answers_sha256=cf032275a48915fcc699ba09e7159367c516ff8579eefdfc25d20d3a197930fe unknown_commands=0
2026-12-02 11:42:23 UTC  DONE  all conditions hold
2026-12-02 11:59:04 UTC  DONE  all conditions hold
```
