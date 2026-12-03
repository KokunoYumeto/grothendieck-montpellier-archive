# How the run worked: Q25_10_25_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_10_25_045

Page: cote 25, scan 45. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:00 UTC  PLACES  places=18 pictures=8 his=0 placed_by_map=36
2026-12-03 15:51:35 UTC  CROP  P03 P03_c01.jpg scan_box=1122,191,1221,269 size=700x552
2026-12-03 15:51:35 UTC  CROP  P04 P04_c01.jpg scan_box=452,369,549,439 size=700x505
2026-12-03 15:51:35 UTC  CROP  P05 P05_c01.jpg scan_box=1203,360,1295,421 size=700x464
2026-12-03 15:51:36 UTC  CROP  P06 P06_c01.jpg scan_box=390,431,1016,496 size=700x73
2026-12-03 15:51:36 UTC  CROP  P07 P07_c01.jpg scan_box=1008,429,1580,493 size=700x78
2026-12-03 15:51:36 UTC  CROP  P10 P10_c01.jpg scan_box=1131,547,1619,620 size=700x105
2026-12-03 15:51:37 UTC  CROP  P10 P10_c02.jpg scan_box=241,616,925,691 size=700x77
2026-12-03 15:51:37 UTC  CROP  P15 P15_c01.jpg scan_box=735,953,911,1002 size=700x195
2026-12-03 15:51:37 UTC  CROP  P16 P16_c01.jpg scan_box=239,966,860,1023 size=700x64
2026-12-03 15:51:37 UTC  CROP  P16 P16_c02.jpg scan_box=853,965,1397,1022 size=700x73
2026-12-03 15:51:38 UTC  CROP  P17 P17_c01.jpg scan_box=1388,955,1666,1022 size=700x169
2026-12-03 15:51:38 UTC  CROP  P20 P20_c01.jpg scan_box=244,1157,350,1239 size=700x542
2026-12-03 15:51:38 UTC  CROP  P21 P21_c01.jpg scan_box=427,1163,514,1222 size=700x475
2026-12-03 15:51:38 UTC  CROP  P25 P25_c01.jpg scan_box=1329,1431,1590,1497 size=700x177
2026-12-03 15:51:38 UTC  CROP  P27 P27_c01.jpg scan_box=1172,1513,1593,1578 size=700x108
2026-12-03 15:51:39 UTC  CROP  P28 P28_c01.jpg scan_box=760,1583,813,1654 size=523x700
2026-12-03 15:51:39 UTC  CROP  P31 P31_c01.jpg scan_box=249,1864,621,1931 size=700x126
2026-12-03 15:51:39 UTC  CROP  P32 P32_c01.jpg scan_box=1159,1861,1651,1927 size=700x94
2026-12-03 15:51:39 UTC  CROP  P33 P33_c01.jpg scan_box=249,1950,823,2011 size=700x74
2026-12-03 15:51:40 UTC  CROP  P36 P36_c01.jpg scan_box=1335,1940,1419,1997 size=700x475
2026-12-03 15:53:31 UTC  READINGS  places=18 letters=18 seen_sha256=9169b08cf6a39a765123447c26c93ac84ade40a59967faafa3cba780e829bbd4
2026-12-03 15:56:30 UTC  CROP  X01 X01_c01.jpg scan_box=1349,1426,1541,1469 size=700x157 on=G07
2026-12-03 15:56:30 UTC  CROP  X02 X02_c01.jpg scan_box=1172,1656,1239,1715 size=700x616 on=G07
2026-12-03 15:56:30 UTC  CROP  X03 X03_c01.jpg scan_box=750,1870,817,1930 size=700x627 on=G08
2026-12-03 15:59:43 UTC  APPLY  places=18 changed=21 page_sha256=6a48446813d2aa5068a3447f85f2f566ca5b8407f3876cba2a389a474daad550 answers_sha256=f3f74f3c103aa5858831180cdf66ac60bdae8c362a07a81cafd9e5173695cc98 unknown_commands=0
2026-12-03 15:59:43 UTC  DONE  all conditions hold
```
