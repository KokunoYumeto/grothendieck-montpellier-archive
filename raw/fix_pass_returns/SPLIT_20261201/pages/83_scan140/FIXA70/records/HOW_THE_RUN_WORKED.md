# How the run worked: FIXA70_83_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_140

Page: cote 83, scan 140. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:36:20 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=14
2026-12-01 15:36:49 UTC  CROP  P01 P01_c01.jpg scan_box=511,161,1044,232 size=700x93
2026-12-01 15:36:49 UTC  CROP  P01 P01_c02.jpg scan_box=1497,172,1674,268 size=700x380
2026-12-01 15:36:49 UTC  CROP  P04 P04_c01.jpg scan_box=394,452,726,570 size=700x249
2026-12-01 15:36:49 UTC  CROP  P04 P04_c02.jpg scan_box=658,445,972,560 size=700x256
2026-12-01 15:36:49 UTC  CROP  P04 P04_c03.jpg scan_box=992,439,1301,541 size=700x231
2026-12-01 15:36:49 UTC  CROP  P04 P04_c04.jpg scan_box=1357,426,1668,540 size=700x257
2026-12-01 15:36:49 UTC  CROP  P05 P05_c01.jpg scan_box=601,758,890,852 size=700x228
2026-12-01 15:36:49 UTC  CROP  P05 P05_c02.jpg scan_box=889,738,1644,859 size=700x112
2026-12-01 15:36:49 UTC  CROP  P06 P06_c01.jpg scan_box=457,862,559,910 size=700x329
2026-12-01 15:36:49 UTC  CROP  P08 P08_c01.jpg scan_box=1262,1028,1402,1118 size=700x450
2026-12-01 15:36:49 UTC  CROP  P09 P09_c01.jpg scan_box=260,1145,777,1308 size=700x221
2026-12-01 15:36:49 UTC  CROP  P10 P10_c01.jpg scan_box=724,1116,1085,1225 size=700x211
2026-12-01 15:36:50 UTC  CROP  P11 P11_c01.jpg scan_box=669,1296,820,1379 size=700x385
2026-12-01 15:36:50 UTC  CROP  P12 P12_c01.jpg scan_box=655,1393,1009,1512 size=700x235
2026-12-01 15:36:50 UTC  CROP  P13 P13_c01.jpg scan_box=697,1657,868,1740 size=700x340
2026-12-01 15:36:50 UTC  CROP  P14 P14_c01.jpg scan_box=670,1734,1009,1822 size=700x182
2026-12-01 15:36:50 UTC  CROP  P14 P14_c02.jpg scan_box=1111,1679,1611,1782 size=700x144
2026-12-01 15:36:50 UTC  CROP  P14 P14_c03.jpg scan_box=974,1770,1262,1841 size=700x173
2026-12-01 15:36:50 UTC  CROP  P14 P14_c04.jpg scan_box=1250,1764,1616,1827 size=700x120
2026-12-01 15:36:50 UTC  CROP  P15 P15_c01.jpg scan_box=509,1906,1088,2006 size=700x121
2026-12-01 15:36:50 UTC  CROP  P17 P17_c01.jpg scan_box=581,2083,844,2167 size=700x224
2026-12-01 15:36:50 UTC  CROP  P17 P17_c02.jpg scan_box=844,2063,1328,2147 size=700x121
2026-12-01 15:36:50 UTC  CROP  P17 P17_c03.jpg scan_box=1301,2052,1677,2143 size=700x169
2026-12-01 15:36:50 UTC  CROP  P17 P17_c04.jpg scan_box=839,2130,1273,2188 size=700x94
2026-12-01 15:36:50 UTC  CROP  P17 P17_c05.jpg scan_box=1187,2121,1673,2194 size=700x105
2026-12-01 15:36:50 UTC  CROP  P18 P18_c01.jpg scan_box=451,2181,1073,2260 size=700x89
2026-12-01 15:37:15 UTC  CROP  P04 P04_c05.jpg scan_box=469,460,618,534 size=700x348
2026-12-01 15:37:15 UTC  CROP  P04 P04_c06.jpg scan_box=1416,442,1497,523 size=700x700
2026-12-01 15:37:15 UTC  CROP  P05 P05_c03.jpg scan_box=812,758,897,842 size=700x692
2026-12-01 15:37:15 UTC  CROP  P09 P09_c02.jpg scan_box=695,1168,771,1305 size=388x700
2026-12-01 15:37:15 UTC  CROP  P10 P10_c02.jpg scan_box=726,1116,826,1203 size=700x609
2026-12-01 15:37:15 UTC  CROP  P12 P12_c02.jpg scan_box=758,1427,879,1504 size=700x445
2026-12-01 15:37:15 UTC  CROP  P13 P13_c02.jpg scan_box=694,1654,871,1745 size=700x360
2026-12-01 15:37:15 UTC  CROP  P14 P14_c05.jpg scan_box=672,1700,1028,1822 size=700x240
2026-12-01 15:37:15 UTC  CROP  P14 P14_c06.jpg scan_box=982,1752,1271,1831 size=700x191
2026-12-01 15:37:15 UTC  CROP  P15 P15_c02.jpg scan_box=505,1934,600,2004 size=700x516
2026-12-01 15:37:15 UTC  CROP  P15 P15_c03.jpg scan_box=886,1905,1034,2005 size=700x473
2026-12-01 15:37:15 UTC  CROP  P17 P17_c06.jpg scan_box=1492,2046,1679,2146 size=700x374
2026-12-01 15:37:16 UTC  CROP  P18 P18_c02.jpg scan_box=986,2164,1357,2263 size=700x187
2026-12-01 15:38:24 UTC  READINGS  places=14 letters=24 seen_sha256=c642f36d9220dfbf65c36fbba3067dce806425d496d3f6908d726833da5d06ff
2026-12-01 15:38:58 UTC  CROP  P01 P01_c03.jpg scan_box=1159,166,1518,277 size=700x216
2026-12-01 15:38:58 UTC  CROP  P04 P04_c07.jpg scan_box=481,460,612,540 size=700x427
2026-12-01 15:38:58 UTC  CROP  P14 P14_c07.jpg scan_box=989,1752,1630,1828 size=700x83
2026-12-01 15:42:10 UTC  APPLY  places=14 changed=10 page_sha256=e483a3fffb9939a22a9b8520df43857a53ccc2c9ac8056386732b40638512ddf answers_sha256=2cfc2ec43cf6e38d62abc1ecf41daf9e9c766454d4be3e31e225f7a745a5620e unknown_commands=0
2026-12-01 15:42:10 UTC  DONE  all conditions hold
2026-12-01 15:43:53 UTC  DONE  all conditions hold
```
