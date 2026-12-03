# How the run worked: Q157x1_03_157-1_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_03_157-1_015

Page: cote 157-1, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 20:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:01:10 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-03 20:02:04 UTC  CROP  P01 P01_c01.jpg scan_box=1080,123,1178,211 size=700x629
2026-12-03 20:02:04 UTC  CROP  P04 P04_c01.jpg scan_box=1203,379,1503,511 size=700x308
2026-12-03 20:02:04 UTC  CROP  P07 P07_c01.jpg scan_box=510,883,820,965 size=700x185
2026-12-03 20:02:04 UTC  CROP  P08 P08_c01.jpg scan_box=1018,942,1200,1036 size=700x362
2026-12-03 20:02:04 UTC  CROP  P09 P09_c01.jpg scan_box=549,1411,784,1506 size=700x283
2026-12-03 20:02:04 UTC  CROP  P10 P10_c01.jpg scan_box=748,1551,896,1657 size=700x501
2026-12-03 20:02:04 UTC  CROP  P11 P11_c01.jpg scan_box=909,1887,1103,1992 size=700x379
2026-12-03 20:02:05 UTC  CROP  P12 P12_c01.jpg scan_box=369,2089,453,2190 size=582x700
2026-12-03 20:02:05 UTC  CROP  P13 P13_c01.jpg scan_box=563,2094,666,2177 size=700x564
2026-12-03 20:02:05 UTC  CROP  P14 P14_c01.jpg scan_box=689,2128,1157,2219 size=700x136
2026-12-03 20:02:05 UTC  CROP  P14 P14_c02.jpg scan_box=703,2267,1085,2357 size=700x165
2026-12-03 20:03:29 UTC  READINGS  places=10 letters=10 seen_sha256=30ca87559ec382deb1940eef7fb5c2e0d3216207e7e6a3767cdf1bec6400ce62
2026-12-03 20:04:47 UTC  CROP  P09 P09_c02.jpg scan_box=725,1424,781,1486 size=632x700
2026-12-03 20:04:47 UTC  CROP  P11 P11_c02.jpg scan_box=1117,1908,1225,2005 size=700x629
2026-12-03 20:06:05 UTC  APPLY  places=10 changed=9 page_sha256=0201c87387b1c98f959096f55ddc9dd441bad9e43853924ecfbcd1af2757c160 answers_sha256=f25aae3f1b73c384b2afb574515bfa26807761c75db2248505e8b031ad7f0c8b unknown_commands=0
2026-12-03 20:06:05 UTC  DONE  all conditions hold
2026-12-03 20:12:42 UTC  DONE  all conditions hold
```
