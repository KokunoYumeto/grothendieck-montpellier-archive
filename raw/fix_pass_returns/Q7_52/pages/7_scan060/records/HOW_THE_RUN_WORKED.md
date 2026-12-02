# How the run worked: Q7_52_7_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_52_7_060

Page: cote 7, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:55 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-02 12:03:45 UTC  CROP  P01 P01_c01.jpg scan_box=249,285,417,362 size=700x321
2026-12-02 12:03:46 UTC  CROP  P02 P02_c01.jpg scan_box=602,366,812,442 size=700x253
2026-12-02 12:03:46 UTC  CROP  P03 P03_c01.jpg scan_box=281,524,371,599 size=700x583
2026-12-02 12:03:46 UTC  CROP  P04 P04_c01.jpg scan_box=266,641,350,712 size=700x592
2026-12-02 12:03:47 UTC  CROP  P05 P05_c01.jpg scan_box=562,704,764,778 size=700x256
2026-12-02 12:03:47 UTC  CROP  P06 P06_c01.jpg scan_box=1495,786,1649,852 size=700x300
2026-12-02 12:03:48 UTC  CROP  P07 P07_c01.jpg scan_box=299,844,644,919 size=700x152
2026-12-02 12:03:48 UTC  CROP  P08 P08_c01.jpg scan_box=1156,909,1287,998 size=700x476
2026-12-02 12:03:48 UTC  CROP  P12 P12_c01.jpg scan_box=1000,1496,1139,1589 size=700x468
2026-12-02 12:03:49 UTC  CROP  P12 P12_c02.jpg scan_box=1225,1477,1536,1574 size=700x218
2026-12-02 12:03:49 UTC  CROP  P13 P13_c01.jpg scan_box=618,1719,778,1828 size=700x477
2026-12-02 12:03:49 UTC  CROP  P13 P13_c02.jpg scan_box=941,1686,1330,1828 size=700x256
2026-12-02 12:03:50 UTC  CROP  P13 P13_c03.jpg scan_box=1021,1900,1657,2000 size=700x110
2026-12-02 12:03:50 UTC  CROP  P14 P14_c01.jpg scan_box=1325,1969,1522,2039 size=700x249
2026-12-02 12:03:50 UTC  CROP  P15 P15_c01.jpg scan_box=1453,1920,1658,2020 size=700x341
2026-12-02 12:03:51 UTC  CROP  P16 P16_c01.jpg scan_box=1093,1972,1295,2055 size=700x288
2026-12-02 12:03:51 UTC  CROP  P17 P17_c01.jpg scan_box=948,2067,1117,2128 size=700x253
2026-12-02 12:03:51 UTC  CROP  P18 P18_c01.jpg scan_box=19,927,255,1068 size=700x418
2026-12-02 12:05:39 UTC  CROP  P15 P15_c02.jpg scan_box=1582,1960,1685,2039 size=700x537
2026-12-02 12:05:39 UTC  CROP  P12 P12_c03.jpg scan_box=511,1531,839,1616 size=700x181
2026-12-02 12:06:09 UTC  READINGS  places=17 letters=33 seen_sha256=f90d4fac7871265a095c0fedeba6098d777f291214f11939e96252fbe547619a
2026-12-02 12:08:21 UTC  CROP  P14 P14_c02.jpg scan_box=1486,1892,1672,1964 size=700x271
2026-12-02 12:09:53 UTC  CROP  X01 X01_c01.jpg scan_box=253,1339,467,1435 size=700x314 on=G03
2026-12-02 12:09:53 UTC  CROP  X02 X02_c01.jpg scan_box=1217,838,1338,913 size=700x434 on=G02
2026-12-02 12:14:34 UTC  APPLY  places=17 changed=10 page_sha256=ad9234c819e3365f38351aab2595af53dc1a2cda37bb369c25a65d11c2cbb0b8 answers_sha256=713bc2972dc3476570ccd92722e63bfac0c754ad1af9e2f1fd170a9e266d84a0 unknown_commands=0
2026-12-02 12:14:34 UTC  DONE  all conditions hold
2026-12-02 12:16:56 UTC  APPLY  places=17 changed=10 page_sha256=ad9234c819e3365f38351aab2595af53dc1a2cda37bb369c25a65d11c2cbb0b8 answers_sha256=2786dd6aa3d41f50c84924253f406ae67d0242604ba0adfb6f9a0d5e4cbe2ea8 unknown_commands=0
2026-12-02 12:16:56 UTC  DONE  all conditions hold
2026-12-02 12:17:13 UTC  DONE  all conditions hold
```
