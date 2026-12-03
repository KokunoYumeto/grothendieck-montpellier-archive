# How the run worked: Q156x6_10_156-6_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_10_156-6_083

Page: cote 156-6, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 12:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 7 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:41:44 UTC  PLACES  places=19 pictures=4 his=8 placed_by_map=25
2026-12-03 12:43:12 UTC  CROP  P01 P01_c01.jpg scan_box=642,267,1016,408 size=700x264
2026-12-03 12:43:12 UTC  CROP  P01 P01_c02.jpg scan_box=1210,252,1604,390 size=700x245
2026-12-03 12:43:13 UTC  CROP  P02 P02_c01.jpg scan_box=690,390,853,457 size=700x288
2026-12-03 12:43:13 UTC  CROP  P03 P03_c01.jpg scan_box=316,502,646,566 size=700x136
2026-12-03 12:43:13 UTC  CROP  P05 P05_c01.jpg scan_box=1059,584,1163,667 size=700x559
2026-12-03 12:43:13 UTC  CROP  P06 P06_c01.jpg scan_box=320,714,470,790 size=700x355
2026-12-03 12:43:13 UTC  CROP  P07 P07_c01.jpg scan_box=682,689,893,790 size=700x335
2026-12-03 12:43:13 UTC  CROP  P08 P08_c01.jpg scan_box=1283,676,1473,774 size=700x361
2026-12-03 12:43:13 UTC  CROP  P09 P09_c01.jpg scan_box=492,823,590,919 size=700x686
2026-12-03 12:43:14 UTC  CROP  P10 P10_c01.jpg scan_box=1218,783,1516,878 size=700x223
2026-12-03 12:43:14 UTC  CROP  P11 P11_c01.jpg scan_box=1287,895,1507,993 size=700x312
2026-12-03 12:43:14 UTC  CROP  P12 P12_c01.jpg scan_box=829,1103,1283,1204 size=700x156
2026-12-03 12:43:14 UTC  CROP  P12 P12_c02.jpg scan_box=640,1214,900,1322 size=700x291
2026-12-03 12:43:14 UTC  CROP  P13 P13_c01.jpg scan_box=666,1395,860,1490 size=700x343
2026-12-03 12:43:14 UTC  CROP  P14 P14_c01.jpg scan_box=887,1404,1183,1722 size=652x700
2026-12-03 12:43:14 UTC  CROP  P15 P15_c01.jpg scan_box=602,1728,954,1811 size=700x165
2026-12-03 12:43:15 UTC  CROP  P18 P18_c01.jpg scan_box=784,1922,875,1993 size=700x546
2026-12-03 12:43:15 UTC  CROP  P21 P21_c01.jpg scan_box=1451,2004,1638,2066 size=700x232
2026-12-03 12:43:15 UTC  CROP  P22 P22_c01.jpg scan_box=427,2107,741,2179 size=700x161
2026-12-03 12:43:15 UTC  CROP  P22 P22_c02.jpg scan_box=1029,2097,1381,2182 size=700x169
2026-12-03 12:43:15 UTC  CROP  P26 P26_c01.jpg scan_box=1424,2045,1608,2191 size=700x555 on=G04
2026-12-03 12:44:57 UTC  READINGS  places=19 letters=36 seen_sha256=78cf12aabec9aada430d640c5092a6e0cd05d20d5d0654b85010c69df17bd189
2026-12-03 12:46:52 UTC  CROP  P22 P22_c03.jpg scan_box=737,2102,1002,2182 size=700x211
2026-12-03 12:46:52 UTC  CROP  P26 P26_c02.jpg scan_box=1474,2099,1595,2158 size=700x341 on=G04
2026-12-03 12:49:31 UTC  APPLY  places=19 changed=10 page_sha256=393c6be069206f00e6006abb5ddb251634102dc11826664b4bc414c43b550797 answers_sha256=a29f47d46bdedd3d3e99df2873ca0440a22c7b64be92fdc6d2407d27169fa568 unknown_commands=0
2026-12-03 12:49:31 UTC  DONE  all conditions hold
2026-12-03 12:50:32 UTC  DONE  all conditions hold
```
