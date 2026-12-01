# How the run worked: N34_12_34_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_146

Page: cote 34, scan 146. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:57:38 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-01 17:58:29 UTC  CROP  P03 P03_c01.jpg scan_box=560,125,788,198 size=700x224
2026-12-01 17:58:30 UTC  CROP  P08 P08_c01.jpg scan_box=1396,418,1465,479 size=700x619
2026-12-01 17:58:31 UTC  CROP  P09 P09_c01.jpg scan_box=1322,364,1672,480 size=700x232
2026-12-01 17:58:32 UTC  CROP  P12 P12_c01.jpg scan_box=973,532,1072,601 size=700x488
2026-12-01 17:58:34 UTC  CROP  P15 P15_c01.jpg scan_box=1350,973,1620,1068 size=700x246
2026-12-01 17:58:35 UTC  CROP  P23 P23_c01.jpg scan_box=875,1769,1115,1847 size=700x228
2026-12-01 17:58:35 UTC  CROP  P23 P23_c02.jpg scan_box=814,1841,934,1947 size=700x618
2026-12-01 17:58:36 UTC  CROP  P23 P23_c03.jpg scan_box=704,1947,974,2035 size=700x228
2026-12-01 17:58:37 UTC  CROP  P23 P23_c04.jpg scan_box=1053,1832,1367,2024 size=700x428
2026-12-01 17:58:38 UTC  CROP  P25 P25_c01.jpg scan_box=451,2043,556,2132 size=700x593
2026-12-01 17:58:39 UTC  CROP  P25 P25_c02.jpg scan_box=568,2028,882,2136 size=700x241
2026-12-01 17:59:37 UTC  READINGS  places=7 letters=12 seen_sha256=b716cad6abefd1abcc00f4d0bb66d33fb5912c025285f1cdacb715f1be40fe7c
2026-12-01 18:01:40 UTC  APPLY  places=7 changed=6 page_sha256=55f3d5133d404b435c95852655247972ed42d3b1799e4feb77a54d768409f42d answers_sha256=c5620e1a566eabc880c9fcf320eb8d3d6b6d71a9819deb0587eb69988074a758 unknown_commands=0
2026-12-01 18:01:40 UTC  DONE  all conditions hold
2026-12-01 18:10:09 UTC  DONE  all conditions hold
```
