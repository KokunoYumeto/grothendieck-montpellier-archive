# How the run worked: Q57_23_57_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_23_57_122

Page: cote 57, scan 122. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:19 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=25
2026-12-03 14:26:46 UTC  CROP  P01 P01_c01.jpg scan_box=289,53,856,175 size=700x151
2026-12-03 14:26:47 UTC  CROP  P02 P02_c01.jpg scan_box=648,194,1087,410 size=700x344
2026-12-03 14:26:47 UTC  CROP  P03 P03_c01.jpg scan_box=936,369,1392,440 size=700x109
2026-12-03 14:26:47 UTC  CROP  P03 P03_c02.jpg scan_box=1051,384,1676,529 size=700x162 on=page.jpg
2026-12-03 14:26:47 UTC  CROP  P04 P04_c01.jpg scan_box=570,607,873,718 size=700x256
2026-12-03 14:26:47 UTC  CROP  P05 P05_c01.jpg scan_box=568,692,1057,815 size=700x176
2026-12-03 14:26:47 UTC  CROP  P06 P06_c01.jpg scan_box=1319,686,1432,770 size=700x520
2026-12-03 14:26:48 UTC  CROP  P07 P07_c01.jpg scan_box=1462,597,1676,765 size=700x550 on=page.jpg
2026-12-03 14:26:48 UTC  CROP  P08 P08_c01.jpg scan_box=798,815,941,924 size=700x534
2026-12-03 14:26:48 UTC  CROP  P09 P09_c01.jpg scan_box=318,1135,503,1263 size=700x484
2026-12-03 14:26:48 UTC  CROP  P10 P10_c01.jpg scan_box=1226,1059,1522,1154 size=700x225
2026-12-03 14:26:48 UTC  CROP  P11 P11_c01.jpg scan_box=863,1213,1512,1349 size=700x147
2026-12-03 14:26:48 UTC  CROP  P14 P14_c01.jpg scan_box=285,1556,678,1689 size=700x237
2026-12-03 14:26:48 UTC  CROP  P14 P14_c02.jpg scan_box=675,1478,1170,1657 size=700x253
2026-12-03 14:26:49 UTC  CROP  P14 P14_c03.jpg scan_box=1156,1493,1646,1635 size=700x203
2026-12-03 14:26:49 UTC  CROP  P15 P15_c01.jpg scan_box=580,1673,743,1773 size=700x429
2026-12-03 14:26:49 UTC  CROP  P16 P16_c01.jpg scan_box=1036,1677,1165,1754 size=700x418
2026-12-03 14:26:49 UTC  CROP  P17 P17_c01.jpg scan_box=780,1751,1006,1884 size=700x412
2026-12-03 14:26:49 UTC  CROP  P19 P19_c01.jpg scan_box=614,1934,1285,2044 size=700x115
2026-12-03 14:26:49 UTC  CROP  P20 P20_c01.jpg scan_box=495,1981,583,2082 size=610x700
2026-12-03 14:26:49 UTC  CROP  P21 P21_c01.jpg scan_box=850,2008,1112,2082 size=700x198
2026-12-03 14:26:50 UTC  CROP  P22 P22_c01.jpg scan_box=1093,1998,1437,2078 size=700x163
2026-12-03 14:26:50 UTC  CROP  P23 P23_c01.jpg scan_box=1429,1993,1676,2090 size=700x275
2026-12-03 14:26:50 UTC  CROP  P24 P24_c01.jpg scan_box=408,2069,562,2135 size=700x300
2026-12-03 14:26:50 UTC  CROP  P25 P25_c01.jpg scan_box=990,2068,1194,2140 size=700x247
2026-12-03 14:26:50 UTC  CROP  P26 P26_c01.jpg scan_box=59,1384,472,1691 size=700x520 on=G05
2026-12-03 14:26:50 UTC  CROP  P26 P26_c02.jpg scan_box=145,1636,660,1994 size=700x487 on=G05
2026-12-03 14:28:34 UTC  CROP  P03 P03_c03.jpg scan_box=1409,434,1676,525 size=700x239 on=page.jpg
2026-12-03 14:30:35 UTC  CROP  P26 P26_c03.jpg scan_box=190,1684,682,2116 size=700x615 on=G05
2026-12-03 14:31:24 UTC  READINGS  places=24 letters=47 seen_sha256=b7e426073916cb6ea5229356bbc8113a651c6404d2bd4b8c76bde0e62efeca1f
2026-12-03 14:36:21 UTC  APPLY  places=24 changed=8 page_sha256=ac9485e4452275a16397217ccefc5bf564464817eb0eb1d861e1c0d1ab1d496a answers_sha256=a9be93d69bbd16b1704ffc58502f9846e220aad22bc48e05520904792d0bc0fb unknown_commands=0
2026-12-03 14:36:21 UTC  DONE  all conditions hold
2026-12-03 14:50:51 UTC  DONE  all conditions hold
```
