# How the run worked: Q1_37_1_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_37_1_008

Page: cote 1, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:16 UTC  PLACES  places=27 pictures=9 his=2 placed_by_map=34
2026-12-02 08:24:16 UTC  CROP  P02 P02_c01.jpg scan_box=969,145,1054,195 size=700x412
2026-12-02 08:24:16 UTC  CROP  P03 P03_c01.jpg scan_box=937,189,1183,261 size=700x205
2026-12-02 08:24:16 UTC  CROP  P05 P05_c01.jpg scan_box=686,256,961,349 size=700x237
2026-12-02 08:24:17 UTC  CROP  P09 P09_c01.jpg scan_box=404,689,480,768 size=673x700
2026-12-02 08:24:17 UTC  CROP  P11 P11_c01.jpg scan_box=1561,752,1636,831 size=665x700
2026-12-02 08:24:17 UTC  CROP  P13 P13_c01.jpg scan_box=670,834,767,910 size=700x548
2026-12-02 08:24:17 UTC  CROP  P15 P15_c01.jpg scan_box=1360,977,1665,1048 size=700x163
2026-12-02 08:24:17 UTC  CROP  P16 P16_c01.jpg scan_box=505,1206,676,1298 size=700x377
2026-12-02 08:24:17 UTC  CROP  P17 P17_c01.jpg scan_box=676,1370,833,1443 size=700x325
2026-12-02 08:24:18 UTC  CROP  P17 P17_c02.jpg scan_box=1257,1373,1415,1455 size=700x363
2026-12-02 08:24:18 UTC  CROP  P18 P18_c01.jpg scan_box=443,1455,607,1558 size=700x440
2026-12-02 08:24:18 UTC  CROP  P19 P19_c01.jpg scan_box=1029,1529,1183,1612 size=700x377
2026-12-02 08:24:18 UTC  CROP  P19 P19_c02.jpg scan_box=1317,1435,1681,1589 size=700x296
2026-12-02 08:24:18 UTC  CROP  P21 P21_c01.jpg scan_box=998,1792,1608,1858 size=700x76
2026-12-02 08:24:18 UTC  CROP  P22 P22_c01.jpg scan_box=550,1801,1270,1893 size=700x89
2026-12-02 08:24:19 UTC  CROP  P22 P22_c02.jpg scan_box=568,1975,1107,2223 size=700x322
2026-12-02 08:24:19 UTC  CROP  P23 P23_c01.jpg scan_box=368,2239,1012,2309 size=700x76
2026-12-02 08:24:19 UTC  CROP  P25 P25_c01.jpg scan_box=1369,2197,1604,2324 size=700x378
2026-12-02 08:24:19 UTC  CROP  P27 P27_c01.jpg scan_box=476,2314,555,2391 size=700x682
2026-12-02 08:24:19 UTC  CROP  P28 P28_c01.jpg scan_box=606,2317,692,2394 size=700x627
2026-12-02 08:24:19 UTC  CROP  P29 P29_c01.jpg scan_box=878,2279,1000,2373 size=700x539
2026-12-02 08:24:19 UTC  CROP  P32 P32_c01.jpg scan_box=654,2403,716,2482 size=549x700
2026-12-02 08:24:20 UTC  CROP  P34 P34_c01.jpg scan_box=1279,2478,1381,2572 size=700x645
2026-12-02 08:24:20 UTC  CROP  P35 P35_c01.jpg scan_box=30,1441,366,1949 size=463x700 on=page.jpg
2026-12-02 08:24:20 UTC  CROP  P36 P36_c01.jpg scan_box=21,1931,512,2581 size=529x700 on=page.jpg
2026-12-02 08:24:55 UTC  CROP  P16 P16_c02.jpg scan_box=564,1149,1249,1213 size=700x65
2026-12-02 08:24:55 UTC  CROP  P01 P01_c01.jpg scan_box=551,132,736,203 size=700x269
2026-12-02 08:24:55 UTC  CROP  P20 P20_c01.jpg scan_box=886,1676,1044,1744 size=700x301
2026-12-02 08:24:55 UTC  CROP  P26 P26_c01.jpg scan_box=1572,2235,1717,2317 size=700x396
2026-12-02 08:26:17 UTC  READINGS  places=27 letters=54 seen_sha256=ade9eaa120aebd10a2fd216187fc0f76d164928522664ef3986feaef7187ebfb
2026-12-02 08:28:10 UTC  CROP  X01 X01_c01.jpg scan_box=244,339,462,404 size=700x209 on=G01
2026-12-02 08:28:10 UTC  CROP  X02 X02_c01.jpg scan_box=284,762,482,821 size=700x209 on=G02
2026-12-02 08:30:26 UTC  APPLY  places=27 changed=12 page_sha256=45a3924182a4240d31dc60445ad3bf4d2c5d479f4cefb04e654952dc13189baa answers_sha256=0dd8863d6c703174ee8684a5f1363719e010c0d227673c49e9d31a47d0c871af unknown_commands=0
2026-12-02 08:30:26 UTC  DONE  all conditions hold
2026-12-02 09:13:43 UTC  DONE  all conditions hold
```
