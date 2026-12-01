# How the run worked: P84_02_84_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_02_84_010

Page: cote 84, scan 10. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:36:45 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-01 18:37:57 UTC  CROP  P01 P01_c01.jpg scan_box=851,62,930,120 size=700x514
2026-12-01 18:37:58 UTC  CROP  P02 P02_c01.jpg scan_box=1154,43,1277,127 size=700x478
2026-12-01 18:37:59 UTC  CROP  P05 P05_c01.jpg scan_box=194,223,618,333 size=700x182
2026-12-01 18:37:59 UTC  CROP  P06 P06_c01.jpg scan_box=1099,187,1646,299 size=700x143
2026-12-01 18:38:00 UTC  CROP  P07 P07_c01.jpg scan_box=203,350,834,434 size=700x93
2026-12-01 18:38:01 UTC  CROP  P08 P08_c01.jpg scan_box=1185,343,1276,416 size=700x562
2026-12-01 18:38:02 UTC  CROP  P09 P09_c01.jpg scan_box=196,387,867,477 size=700x94
2026-12-01 18:38:03 UTC  CROP  P11 P11_c01.jpg scan_box=472,447,570,521 size=700x529
2026-12-01 18:38:04 UTC  CROP  P12 P12_c01.jpg scan_box=1137,412,1253,468 size=700x338
2026-12-01 18:38:05 UTC  CROP  P14 P14_c01.jpg scan_box=535,928,882,1011 size=700x167
2026-12-01 18:38:05 UTC  CROP  P15 P15_c01.jpg scan_box=929,1352,1195,1471 size=700x313
2026-12-01 18:38:06 UTC  CROP  P16 P16_c01.jpg scan_box=1488,1300,1623,1412 size=700x581
2026-12-01 18:38:06 UTC  CROP  P18 P18_c01.jpg scan_box=646,1666,854,1750 size=700x283
2026-12-01 18:38:07 UTC  CROP  P20 P20_c01.jpg scan_box=770,1824,1084,1919 size=700x212
2026-12-01 18:38:08 UTC  CROP  P21 P21_c01.jpg scan_box=1482,1811,1662,1897 size=700x334
2026-12-01 18:38:09 UTC  CROP  P23 P23_c01.jpg scan_box=180,2078,265,2147 size=700x568
2026-12-01 18:38:11 UTC  CROP  P24 P24_c01.jpg scan_box=434,2271,527,2328 size=700x429
2026-12-01 18:38:12 UTC  CROP  P25 P25_c01.jpg scan_box=156,1800,608,1956 size=700x242 on=G04
2026-12-01 18:38:13 UTC  CROP  P25 P25_c02.jpg scan_box=600,1774,1192,1926 size=700x180 on=G04
2026-12-01 18:38:14 UTC  CROP  P25 P25_c03.jpg scan_box=1170,1722,1663,1894 size=700x244 on=G04
2026-12-01 18:39:54 UTC  READINGS  places=18 letters=35 seen_sha256=d67b4face0886329162c8cafef01a872b97461b1ee2c5b980e0dbc9b4daee27b
2026-12-01 18:42:28 UTC  CROP  P22 P22_c01.jpg scan_box=1083,1924,1209,1989 size=700x361
2026-12-01 18:43:44 UTC  APPLY  places=18 changed=10 page_sha256=b04fe62c34bba2fde053878612abd6934f095500c61f040eaeb964e09c0eec31 answers_sha256=ce0259411cc45074b6a6de753e053815c2438e9cc53d60dabc54a13c04d194c8 unknown_commands=0
2026-12-01 18:43:44 UTC  DONE  all conditions hold
```
