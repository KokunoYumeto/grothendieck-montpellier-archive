# How the run worked: Q84_18_84_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_18_84_097

Page: cote 84, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:44 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=20
2026-12-02 12:44:14 UTC  CROP  P01 P01_c01.jpg scan_box=651,149,763,249 size=700x625
2026-12-02 12:44:14 UTC  CROP  P01 P01_c02.jpg scan_box=801,232,923,303 size=700x407
2026-12-02 12:44:14 UTC  CROP  P02 P02_c01.jpg scan_box=619,496,1049,656 size=700x260
2026-12-02 12:44:14 UTC  CROP  P03 P03_c01.jpg scan_box=1154,678,1287,747 size=700x363
2026-12-02 12:44:15 UTC  CROP  P04 P04_c01.jpg scan_box=281,830,356,901 size=700x663
2026-12-02 12:44:15 UTC  CROP  P05 P05_c01.jpg scan_box=591,877,1021,1045 size=700x273
2026-12-02 12:44:15 UTC  CROP  P06 P06_c01.jpg scan_box=1137,1027,1274,1103 size=700x388
2026-12-02 12:44:15 UTC  CROP  P07 P07_c01.jpg scan_box=1434,1026,1561,1080 size=700x298
2026-12-02 12:44:15 UTC  CROP  P08 P08_c01.jpg scan_box=493,1158,675,1223 size=700x250
2026-12-02 12:44:16 UTC  CROP  P09 P09_c01.jpg scan_box=887,1144,999,1213 size=700x431
2026-12-02 12:44:16 UTC  CROP  P10 P10_c01.jpg scan_box=1366,1126,1627,1199 size=700x196
2026-12-02 12:44:16 UTC  CROP  P11 P11_c01.jpg scan_box=312,1254,542,1353 size=700x301
2026-12-02 12:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=821,1352,1003,1433 size=700x312
2026-12-02 12:44:16 UTC  CROP  P14 P14_c01.jpg scan_box=622,1737,1279,1900 size=700x174
2026-12-02 12:44:16 UTC  CROP  P15 P15_c01.jpg scan_box=361,1872,1197,1995 size=700x103
2026-12-02 12:44:17 UTC  CROP  P17 P17_c01.jpg scan_box=1353,1835,1532,1910 size=700x293
2026-12-02 12:44:17 UTC  CROP  P18 P18_c01.jpg scan_box=1399,1933,1501,2007 size=700x508
2026-12-02 12:44:17 UTC  CROP  P19 P19_c01.jpg scan_box=853,2154,983,2221 size=700x361
2026-12-02 12:44:17 UTC  CROP  P20 P20_c01.jpg scan_box=862,2229,959,2313 size=700x606
2026-12-02 12:44:17 UTC  CROP  P20 P20_c02.jpg scan_box=1475,2191,1593,2319 size=645x700
2026-12-02 12:44:18 UTC  CROP  P21 P21_c01.jpg scan_box=104,175,456,320 size=700x288 on=page.jpg
2026-12-02 12:44:18 UTC  CROP  P22 P22_c01.jpg scan_box=850,1223,1142,1379 size=700x374 on=G02
2026-12-02 12:44:18 UTC  CROP  P23 P23_c01.jpg scan_box=28,1619,560,2155 size=695x700 on=page.jpg
2026-12-02 12:45:19 UTC  CROP  P01 P01_c03.jpg scan_box=454,160,544,243 size=700x646
2026-12-02 12:45:19 UTC  CROP  P15 P15_c02.jpg scan_box=640,1860,873,1966 size=700x318
2026-12-02 12:45:19 UTC  CROP  P23 P23_c02.jpg scan_box=156,1687,528,2023 size=700x632 on=page.jpg
2026-12-02 12:46:47 UTC  READINGS  places=21 letters=42 seen_sha256=d2e7bb0e149ea7882e8883432526aa516aa2769fe626a4d673bbd9c2e194ba02
2026-12-02 12:49:48 UTC  CROP  P15 P15_c03.jpg scan_box=20,1835,700,2027 size=700x198 on=page.jpg
2026-12-02 12:49:48 UTC  CROP  X01 X01_c01.jpg scan_box=1018,1226,1599,1322 size=700x116 on=G02
2026-12-02 12:49:48 UTC  CROP  X02 X02_c01.jpg scan_box=1185,1837,1327,1918 size=700x399 on=G04
2026-12-02 12:53:39 UTC  APPLY  places=21 changed=14 page_sha256=9154bf3ed5fb58bb5f4304cdf408da7770a296ca02065c4c4ca8eacfe00cd248 answers_sha256=266b504fb63829da05c6e689bd2fb1e65ce5276f2edf141349b968036afef6bf unknown_commands=0
2026-12-02 12:53:39 UTC  DONE  all conditions hold
2026-12-02 13:27:21 UTC  DONE  all conditions hold
```
