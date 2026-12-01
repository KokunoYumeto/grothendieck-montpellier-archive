# How the run worked: FIXA07_43_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_017

Page: cote 43, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:06:56 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=0
2026-12-01 10:08:30 UTC  CROP  P01 P01_c01.jpg scan_box=183,34,340,122 size=700x392 on=page.jpg
2026-12-01 10:08:31 UTC  CROP  P01 P01_c02.jpg scan_box=475,113,544,217 size=464x700
2026-12-01 10:08:32 UTC  CROP  P02 P02_c01.jpg scan_box=259,468,515,583 size=700x314 on=page.jpg
2026-12-01 10:08:33 UTC  CROP  P02 P02_c02.jpg scan_box=265,755,508,873 size=700x340
2026-12-01 10:08:34 UTC  CROP  P02 P02_c03.jpg scan_box=672,779,835,880 size=700x434
2026-12-01 10:08:35 UTC  CROP  P02 P02_c04.jpg scan_box=1353,778,1666,866 size=700x197
2026-12-01 10:08:36 UTC  CROP  P03 P03_c01.jpg scan_box=228,1025,508,1159 size=700x335 on=page.jpg
2026-12-01 10:08:37 UTC  CROP  P03 P03_c02.jpg scan_box=249,1292,488,1393 size=700x296
2026-12-01 10:08:38 UTC  CROP  P03 P03_c03.jpg scan_box=739,1273,905,1378 size=700x443
2026-12-01 10:08:39 UTC  CROP  P04 P04_c01.jpg scan_box=1158,1181,1389,1270 size=700x270
2026-12-01 10:08:40 UTC  CROP  P04 P04_c02.jpg scan_box=1447,1181,1639,1261 size=700x292
2026-12-01 10:08:41 UTC  CROP  P05 P05_c01.jpg scan_box=1191,1347,1375,1403 size=700x213 on=G03
2026-12-01 10:08:42 UTC  CROP  P06 P06_c01.jpg scan_box=1133,1433,1376,1500 size=700x193
2026-12-01 10:08:43 UTC  CROP  P07 P07_c01.jpg scan_box=1297,1510,1550,1593 size=700x230
2026-12-01 10:08:44 UTC  CROP  P08 P08_c01.jpg scan_box=988,1589,1145,1723 size=700x597 on=page.jpg
2026-12-01 10:08:45 UTC  CROP  P08 P08_c02.jpg scan_box=1261,1643,1501,1699 size=700x163 on=G05
2026-12-01 10:08:46 UTC  CROP  P09 P09_c01.jpg scan_box=460,1770,698,1842 size=700x212
2026-12-01 10:08:47 UTC  CROP  P10 P10_c01.jpg scan_box=741,1838,1238,1921 size=700x117
2026-12-01 10:08:48 UTC  CROP  P11 P11_c01.jpg scan_box=533,1925,1217,2014 size=700x91
2026-12-01 10:08:49 UTC  CROP  P12 P12_c01.jpg scan_box=3,472,298,583 size=700x263 on=page.jpg
2026-12-01 10:08:50 UTC  CROP  P13 P13_c01.jpg scan_box=53,823,324,923 size=700x258 on=page.jpg
2026-12-01 10:12:19 UTC  CROP  P12 P12_c02.jpg scan_box=1110,617,1607,713 size=700x135 on=page.jpg
2026-12-01 10:12:20 UTC  CROP  P13 P13_c02.jpg scan_box=1110,60,1668,160 size=700x125 on=page.jpg
2026-12-01 10:13:14 UTC  READINGS  places=13 letters=21 seen_sha256=d7db307cb1843680af00d5638a260244b0e4b2022da9d8b9b3c7893849a0dc96
2026-12-01 10:13:34 UTC  CROP  P09 P09_c02.jpg scan_box=555,1721,808,1780 size=700x163
2026-12-01 10:13:35 UTC  CROP  P10 P10_c02.jpg scan_box=1237,1832,1418,1904 size=700x278
2026-12-01 10:13:36 UTC  CROP  P11 P11_c02.jpg scan_box=1045,1900,1226,1966 size=700x255
2026-12-01 10:13:37 UTC  CROP  P03 P03_c04.jpg scan_box=179,1063,454,1136 size=700x186 on=page.jpg
2026-12-01 10:13:56 UTC  CROP  P09 P09_c03.jpg scan_box=516,1502,807,1570 size=700x164 on=G04
2026-12-01 10:13:57 UTC  CROP  P02 P02_c05.jpg scan_box=11,484,458,583 size=700x155 on=page.jpg
2026-12-01 10:13:58 UTC  CROP  P02 P02_c06.jpg scan_box=664,846,950,953 size=700x262 on=page.jpg
2026-12-01 10:13:59 UTC  CROP  P08 P08_c03.jpg scan_box=1165,1618,1250,1655 size=700x305 on=G04
2026-12-01 10:14:57 UTC  APPLY  places=13 changed=8 page_sha256=583764779a6f1c568b684b83b640e26199b9bd4c3c8ec7da55a2cd943781f99b answers_sha256=dc635c13ea02d84cb0e5eaa42117136ff611ba14eebaf6d1c3941b767a930632 unknown_commands=0
2026-12-01 10:15:18 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:14 UTC  DONE  all conditions hold
```
