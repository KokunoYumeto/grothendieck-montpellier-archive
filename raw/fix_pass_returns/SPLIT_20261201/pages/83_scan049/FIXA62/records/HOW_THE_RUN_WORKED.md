# How the run worked: FIXA62_83_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_049

Page: cote 83, scan 49. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:23:20 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=17
2026-12-01 15:23:49 UTC  CROP  P01 P01_c01.jpg scan_box=865,69,950,149 size=700x659
2026-12-01 15:23:50 UTC  CROP  P03 P03_c01.jpg scan_box=659,152,782,223 size=700x404
2026-12-01 15:23:50 UTC  CROP  P04 P04_c01.jpg scan_box=1033,153,1141,234 size=700x525
2026-12-01 15:23:50 UTC  CROP  P04 P04_c02.jpg scan_box=1167,152,1645,246 size=700x138
2026-12-01 15:23:51 UTC  CROP  P07 P07_c01.jpg scan_box=871,537,1067,616 size=700x282
2026-12-01 15:23:51 UTC  CROP  P09 P09_c01.jpg scan_box=955,759,1060,845 size=700x573
2026-12-01 15:23:53 UTC  CROP  P10 P10_c01.jpg scan_box=590,896,993,1031 size=700x234
2026-12-01 15:23:54 UTC  CROP  P10 P10_c02.jpg scan_box=177,922,262,1002 size=700x659
2026-12-01 15:23:55 UTC  CROP  P11 P11_c01.jpg scan_box=362,1079,413,1163 size=425x700
2026-12-01 15:23:55 UTC  CROP  P12 P12_c01.jpg scan_box=176,1191,308,1282 size=700x483
2026-12-01 15:23:56 UTC  CROP  P13 P13_c01.jpg scan_box=463,1446,703,1612 size=700x484
2026-12-01 15:23:56 UTC  CROP  P13 P13_c02.jpg scan_box=692,1438,1089,1530 size=700x162
2026-12-01 15:23:56 UTC  CROP  P13 P13_c03.jpg scan_box=1120,1395,1642,1571 size=700x236 on=page.jpg
2026-12-01 15:23:57 UTC  CROP  P14 P14_c01.jpg scan_box=210,1641,695,1714 size=700x105
2026-12-01 15:23:58 UTC  CROP  P15 P15_c01.jpg scan_box=440,1788,878,1886 size=700x157
2026-12-01 15:23:58 UTC  CROP  P15 P15_c02.jpg scan_box=1040,1794,1468,1871 size=700x126
2026-12-01 15:23:58 UTC  CROP  P16 P16_c01.jpg scan_box=715,1898,876,1954 size=700x243
2026-12-01 15:23:59 UTC  CROP  P17 P17_c01.jpg scan_box=301,2077,614,2141 size=700x143
2026-12-01 15:23:59 UTC  CROP  P17 P17_c02.jpg scan_box=578,2080,939,2144 size=700x124
2026-12-01 15:24:00 UTC  CROP  P18 P18_c01.jpg scan_box=215,2125,528,2208 size=700x186
2026-12-01 15:24:00 UTC  CROP  P19 P19_c01.jpg scan_box=1070,2134,1239,2187 size=700x220
2026-12-01 15:24:01 UTC  CROP  P20 P20_c01.jpg scan_box=1362,2123,1615,2186 size=700x174
2026-12-01 15:24:01 UTC  CROP  P21 P21_c01.jpg scan_box=206,2277,306,2326 size=700x343
2026-12-01 15:24:15 UTC  CROP  P13 P13_c04.jpg scan_box=1088,1395,1427,1551 size=700x322 on=page.jpg
2026-12-01 15:24:15 UTC  CROP  P15 P15_c03.jpg scan_box=1215,1815,1357,1868 size=700x261
2026-12-01 15:24:16 UTC  CROP  P15 P15_c04.jpg scan_box=1044,1821,1090,1868 size=685x700
2026-12-01 15:24:16 UTC  CROP  P15 P15_c05.jpg scan_box=1384,1808,1482,1867 size=700x421
2026-12-01 15:24:17 UTC  CROP  P18 P18_c02.jpg scan_box=331,2130,442,2202 size=700x454
2026-12-01 15:24:17 UTC  CROP  P20 P20_c02.jpg scan_box=1278,2120,1615,2189 size=700x143
2026-12-01 15:24:41 UTC  READINGS  places=17 letters=30 seen_sha256=4a9bdc4b9a79bd1f6455adf540eca314c371ac77958f520c28d86e306dda1e30
2026-12-01 15:26:48 UTC  APPLY  places=17 changed=9 page_sha256=b5576e984096cbe946829d75b6e37f45d083134f5d0174428741c8d62e8b1bf7 answers_sha256=706ca0b56b50c32eeaa67a9214a10a86463964a8e58c6daf57e233a69f6193b5 unknown_commands=0
2026-12-01 15:26:48 UTC  DONE  all conditions hold
2026-12-01 15:55:12 UTC  DONE  all conditions hold
```
