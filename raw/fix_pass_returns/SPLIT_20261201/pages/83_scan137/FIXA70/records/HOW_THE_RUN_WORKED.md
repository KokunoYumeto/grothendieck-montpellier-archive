# How the run worked: FIXA70_83_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_137

Page: cote 83, scan 137. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:23:49 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=11
2026-12-01 15:24:13 UTC  CROP  P01 P01_c01.jpg scan_box=488,279,874,365 size=700x156
2026-12-01 15:24:13 UTC  CROP  P01 P01_c02.jpg scan_box=924,279,1223,376 size=700x227
2026-12-01 15:24:13 UTC  CROP  P03 P03_c01.jpg scan_box=1377,754,1473,816 size=700x452
2026-12-01 15:24:13 UTC  CROP  P04 P04_c01.jpg scan_box=318,891,413,971 size=700x589
2026-12-01 15:24:13 UTC  CROP  P06 P06_c01.jpg scan_box=883,850,1013,959 size=700x587
2026-12-01 15:24:13 UTC  CROP  P08 P08_c01.jpg scan_box=570,1060,858,1156 size=700x233
2026-12-01 15:24:14 UTC  CROP  P09 P09_c01.jpg scan_box=1184,1092,1504,1216 size=700x271
2026-12-01 15:24:14 UTC  CROP  P10 P10_c01.jpg scan_box=1071,1390,1130,1469 size=523x700
2026-12-01 15:24:14 UTC  CROP  P11 P11_c01.jpg scan_box=746,1517,862,1595 size=700x471
2026-12-01 15:24:14 UTC  CROP  P12 P12_c01.jpg scan_box=324,1735,589,1806 size=700x188
2026-12-01 15:24:14 UTC  CROP  P13 P13_c01.jpg scan_box=604,1749,1111,1880 size=700x181
2026-12-01 15:24:14 UTC  CROP  P13 P13_c02.jpg scan_box=1141,1747,1604,1859 size=700x169
2026-12-01 15:24:14 UTC  CROP  P14 P14_c01.jpg scan_box=595,1945,983,2116 size=700x309 on=G05
2026-12-01 15:24:14 UTC  CROP  P14 P14_c02.jpg scan_box=1022,1957,1362,2077 size=700x247 on=G05
2026-12-01 15:24:14 UTC  CROP  P14 P14_c03.jpg scan_box=780,2077,1225,2282 size=700x322
2026-12-01 15:24:14 UTC  CROP  P16 P16_c01.jpg scan_box=17,2015,338,2333 size=700x693
2026-12-01 15:24:34 UTC  CROP  P16 P16_c02.jpg scan_box=43,2014,303,2139 size=700x337 on=page
2026-12-01 15:24:35 UTC  CROP  P16 P16_c03.jpg scan_box=51,2126,323,2262 size=700x350 on=page
2026-12-01 15:24:35 UTC  CROP  P16 P16_c04.jpg scan_box=51,2230,323,2334 size=700x268 on=page
2026-12-01 15:24:35 UTC  CROP  P01 P01_c03.jpg scan_box=924,285,985,367 size=521x700
2026-12-01 15:25:18 UTC  READINGS  places=12 letters=20 seen_sha256=95fda55059f7669096676342421f1a52b865e8e8b168b7a88bbf54eccef0f925
2026-12-01 15:25:44 UTC  CROP  P16 P16_c05.jpg scan_box=11,1990,371,2338 size=700x677 on=page
2026-12-01 15:25:44 UTC  CROP  P16 P16_c06.jpg scan_box=139,2018,327,2119 size=700x376 on=page
2026-12-01 15:25:44 UTC  CROP  P16 P16_c07.jpg scan_box=19,2134,160,2254 size=700x596 on=page
2026-12-01 15:25:45 UTC  CROP  P16 P16_c08.jpg scan_box=83,2238,283,2314 size=700x266 on=page
2026-12-01 15:25:45 UTC  CROP  P13 P13_c03.jpg scan_box=1525,1769,1626,1878 size=649x700
2026-12-01 15:25:45 UTC  CROP  P14 P14_c04.jpg scan_box=758,2091,927,2244 size=700x634 on=G05
2026-12-01 15:27:07 UTC  APPLY  places=12 changed=2 page_sha256=f47d0a83fd94c3c3d6eed63b38830c9f2d71dc94f5a734dd23e67eb23cd20d13 answers_sha256=04eaacad5d43ff30bb6c80652830444410892f614e68191685c879d3f6f4d7de unknown_commands=0
2026-12-01 15:27:07 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
