# How the run worked: FIXA61_83_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA61_83_039

Page: cote 83, scan 39. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:17 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-01 15:24:40 UTC  CROP  P01 P01_c01.jpg scan_box=1381,20,1608,100 size=700x247
2026-12-01 15:24:40 UTC  CROP  P03 P03_c01.jpg scan_box=366,151,554,230 size=700x294
2026-12-01 15:24:40 UTC  CROP  P04 P04_c01.jpg scan_box=1450,195,1520,247 size=700x520
2026-12-01 15:24:40 UTC  CROP  P05 P05_c01.jpg scan_box=897,221,995,323 size=673x700
2026-12-01 15:24:40 UTC  CROP  P07 P07_c01.jpg scan_box=628,408,1125,540 size=700x186
2026-12-01 15:24:41 UTC  CROP  P09 P09_c01.jpg scan_box=444,636,809,737 size=700x194
2026-12-01 15:24:41 UTC  CROP  P09 P09_c02.jpg scan_box=574,741,717,810 size=700x338
2026-12-01 15:24:41 UTC  CROP  P09 P09_c03.jpg scan_box=806,651,1175,825 size=700x330
2026-12-01 15:24:41 UTC  CROP  P10 P10_c01.jpg scan_box=511,847,682,926 size=700x323
2026-12-01 15:24:41 UTC  CROP  P11 P11_c01.jpg scan_box=686,934,1007,1028 size=700x205
2026-12-01 15:24:41 UTC  CROP  P11 P11_c02.jpg scan_box=714,1008,1186,1110 size=700x151
2026-12-01 15:24:41 UTC  CROP  P12 P12_c01.jpg scan_box=502,1346,888,1451 size=700x190
2026-12-01 15:24:41 UTC  CROP  P12 P12_c02.jpg scan_box=971,1313,1268,1467 size=700x363
2026-12-01 15:24:41 UTC  CROP  P13 P13_c01.jpg scan_box=552,1489,1006,1607 size=700x182
2026-12-01 15:24:41 UTC  CROP  P13 P13_c02.jpg scan_box=1113,1461,1635,1607 size=700x196
2026-12-01 15:24:41 UTC  CROP  P14 P14_c01.jpg scan_box=1373,1624,1638,1723 size=700x262
2026-12-01 15:24:41 UTC  CROP  P15 P15_c01.jpg scan_box=227,1762,537,1856 size=700x212
2026-12-01 15:24:41 UTC  CROP  P16 P16_c01.jpg scan_box=952,1878,1210,1963 size=700x231
2026-12-01 15:24:41 UTC  CROP  P17 P17_c01.jpg scan_box=641,2067,1346,2200 size=700x132
2026-12-01 15:27:28 UTC  CROP  P11 P11_c03.jpg scan_box=658,932,1173,1132 size=700x272 on=page
2026-12-01 15:27:28 UTC  CROP  P13 P13_c03.jpg scan_box=849,1511,1023,1619 size=700x434
2026-12-01 15:27:28 UTC  CROP  P13 P13_c04.jpg scan_box=1149,1469,1638,1594 size=700x179
2026-12-01 15:27:28 UTC  CROP  P17 P17_c02.jpg scan_box=637,2082,1544,2184 size=700x79
2026-12-01 15:27:28 UTC  CROP  P17 P17_c03.jpg scan_box=990,2089,1286,2168 size=700x187
2026-12-01 15:28:01 UTC  READINGS  places=14 letters=25 seen_sha256=5b655a8d241976761be84cabcd0d0e1b25374dfdefeff08e5023db1b5f6212d3
2026-12-01 15:28:13 UTC  CROP  P17 P17_c04.jpg scan_box=641,2120,1317,2190 size=700x72
2026-12-01 15:28:13 UTC  CROP  P12 P12_c03.jpg scan_box=500,1365,739,1435 size=700x205
2026-12-01 15:28:13 UTC  CROP  P04 P04_c02.jpg scan_box=140,235,329,359 size=700x459
2026-12-01 15:29:33 UTC  APPLY  places=14 changed=5 page_sha256=511f1d97fc1e0e65fde32585c0e19cdce03e8bfab067ee4684b6f974d75a9cec answers_sha256=156d0be125d29af04ab208222756694cee3ef5d1fc4f81a3616d6ab33486df80 unknown_commands=0
2026-12-01 15:29:48 UTC  DONE  all conditions hold
2026-12-01 15:44:08 UTC  DONE  all conditions hold
```
