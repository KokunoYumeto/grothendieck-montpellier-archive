# How the run worked: P79_03_79_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_03_79_133

Page: cote 79, scan 133. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:33:17 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-01 18:34:09 UTC  CROP  P02 P02_c01.jpg scan_box=704,212,833,274 size=700x336
2026-12-01 18:34:10 UTC  CROP  P03 P03_c01.jpg scan_box=910,265,1040,332 size=700x361
2026-12-01 18:34:11 UTC  CROP  P03 P03_c02.jpg scan_box=1431,242,1616,319 size=700x291
2026-12-01 18:34:13 UTC  CROP  P04 P04_c01.jpg scan_box=558,436,823,552 size=700x306
2026-12-01 18:34:15 UTC  CROP  P05 P05_c01.jpg scan_box=1022,409,1314,547 size=700x331 on=G01
2026-12-01 18:34:17 UTC  CROP  P06 P06_c01.jpg scan_box=960,574,1199,686 size=700x328 on=G01
2026-12-01 18:34:18 UTC  CROP  P06 P06_c02.jpg scan_box=898,684,1295,815 size=700x231
2026-12-01 18:34:19 UTC  CROP  P08 P08_c01.jpg scan_box=1289,1049,1658,1160 size=700x211
2026-12-01 18:34:19 UTC  CROP  P09 P09_c01.jpg scan_box=688,1186,813,1281 size=700x532
2026-12-01 18:34:20 UTC  CROP  P10 P10_c01.jpg scan_box=867,1180,1041,1267 size=700x350
2026-12-01 18:34:22 UTC  CROP  P12 P12_c01.jpg scan_box=276,1445,710,1622 size=700x285
2026-12-01 18:34:24 UTC  CROP  P13 P13_c01.jpg scan_box=272,1621,571,1737 size=700x272
2026-12-01 18:34:25 UTC  CROP  P15 P15_c01.jpg scan_box=562,1707,683,1783 size=700x440
2026-12-01 18:34:53 UTC  CROP  P16 P16_c01.jpg scan_box=1227,1728,1632,1869 size=700x244
2026-12-01 18:34:53 UTC  CROP  P16 P16_c02.jpg scan_box=519,1908,770,2013 size=700x293
2026-12-01 18:34:54 UTC  CROP  P16 P16_c03.jpg scan_box=752,2021,1123,2114 size=700x175
2026-12-01 18:34:55 UTC  CROP  P16 P16_c04.jpg scan_box=743,2144,1573,2243 size=700x83
2026-12-01 18:34:55 UTC  CROP  P18 P18_c01.jpg scan_box=864,2236,1649,2335 size=700x88
2026-12-01 18:34:56 UTC  CROP  P19 P19_c01.jpg scan_box=43,97,462,533 size=673x700
2026-12-01 18:34:57 UTC  CROP  P19 P19_c02.jpg scan_box=35,371,567,760 size=700x512
2026-12-01 18:34:57 UTC  CROP  P20 P20_c01.jpg scan_box=2,751,466,1066 size=700x475
2026-12-01 18:34:58 UTC  CROP  P21 P21_c01.jpg scan_box=44,1792,453,2258 size=614x700 on=G04
2026-12-01 18:34:59 UTC  CROP  P11 P11_c01.jpg scan_box=1060,1262,1376,1381 size=700x264
2026-12-01 18:37:39 UTC  READINGS  places=18 letters=36 seen_sha256=c4b84cec97f723744bcb7e33db1ff73773daa04ea4817f4793b9758011d1bbe7
2026-12-01 18:38:37 UTC  CROP  P19 P19_c03.jpg scan_box=30,570,262,777 size=700x625
2026-12-01 18:40:15 UTC  APPLY  places=18 changed=7 page_sha256=1a709a5673c20a96d2baa17084554032aab2f95a3a058055ac701a3c9c1ca0e9 answers_sha256=2e770c45f9612aa76801f0c050be0cce6fcc72b0f87b40e7ea24f56749b83a39 unknown_commands=0
2026-12-01 18:40:15 UTC  DONE  all conditions hold
```
