# How the run worked: P70_07_70_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_07_70_092

Page: cote 70, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 18:41:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 18:35:48 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=26
2026-12-01 18:37:00 UTC  CROP  P01 P01_c01.jpg scan_box=1101,17,1376,113 size=700x244
2026-12-01 18:37:02 UTC  CROP  P02 P02_c01.jpg scan_box=847,180,946,265 size=700x601
2026-12-01 18:37:03 UTC  CROP  P03 P03_c01.jpg scan_box=1422,225,1621,287 size=700x218
2026-12-01 18:37:04 UTC  CROP  P05 P05_c01.jpg scan_box=929,501,1194,615 size=700x301
2026-12-01 18:37:06 UTC  CROP  P06 P06_c01.jpg scan_box=894,609,1572,685 size=700x78
2026-12-01 18:37:09 UTC  CROP  P07 P07_c01.jpg scan_box=680,655,821,776 size=700x601
2026-12-01 18:37:13 UTC  CROP  P08 P08_c01.jpg scan_box=851,787,1152,877 size=700x209
2026-12-01 18:37:15 UTC  CROP  P09 P09_c01.jpg scan_box=1187,922,1314,989 size=700x369
2026-12-01 18:37:17 UTC  CROP  P11 P11_c01.jpg scan_box=777,1458,1095,1529 size=700x156
2026-12-01 18:37:19 UTC  CROP  P13 P13_c01.jpg scan_box=997,1502,1242,1608 size=700x303
2026-12-01 18:37:21 UTC  CROP  P15 P15_c01.jpg scan_box=871,1641,1230,1737 size=700x187
2026-12-01 18:37:22 UTC  CROP  P16 P16_c01.jpg scan_box=1319,1641,1388,1724 size=582x700
2026-12-01 18:37:24 UTC  CROP  P18 P18_c01.jpg scan_box=1283,1753,1587,1845 size=700x212
2026-12-01 18:37:25 UTC  CROP  P19 P19_c01.jpg scan_box=645,1847,901,1953 size=700x290
2026-12-01 18:37:25 UTC  CROP  P19 P19_c02.jpg scan_box=1017,1862,1202,1951 size=700x337
2026-12-01 18:37:26 UTC  CROP  P19 P19_c03.jpg scan_box=1466,1920,1623,2017 size=700x432
2026-12-01 18:37:27 UTC  CROP  P20 P20_c01.jpg scan_box=1134,2030,1234,2116 size=700x602
2026-12-01 18:37:28 UTC  CROP  P21 P21_c01.jpg scan_box=1203,2031,1461,2118 size=700x236
2026-12-01 18:37:30 UTC  CROP  P25 P25_c01.jpg scan_box=636,2288,867,2350 size=700x188
2026-12-01 18:38:39 UTC  READINGS  places=17 letters=31 seen_sha256=6b0e677b94a3ba8d06fe4d80be2ee9fab5190ca57833fadeecea548d19963d67
2026-12-01 18:40:05 UTC  CROP  P10 P10_c01.jpg scan_box=1336,1013,1639,1125 size=700x259
2026-12-01 18:40:06 UTC  CROP  P25 P25_c02.jpg scan_box=649,2275,733,2363 size=668x700
2026-12-01 18:41:50 UTC  APPLY  places=17 changed=9 page_sha256=e07ad298b8dc7acb6904206fd1f03875172eeebe97f70d2d2c36dc5a4875bc06 answers_sha256=3d6c90be5e3487b2c50f58d136c9f2c7a4dea4157c89c8495f4bd7e1d3198713 unknown_commands=0
2026-12-01 18:41:51 UTC  DONE  all conditions hold
```
