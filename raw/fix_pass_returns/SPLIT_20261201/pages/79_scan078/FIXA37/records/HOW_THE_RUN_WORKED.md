# How the run worked: FIXA37_79_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA37_79_078

Page: cote 79, scan 78. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:12 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=16
2026-12-01 15:21:35 UTC  CROP  P01 P01_c01.jpg scan_box=953,49,1157,132 size=700x285
2026-12-01 15:21:35 UTC  CROP  P02 P02_c01.jpg scan_box=566,174,819,245 size=700x196
2026-12-01 15:21:35 UTC  CROP  P03 P03_c01.jpg scan_box=295,299,434,388 size=700x448
2026-12-01 15:21:35 UTC  CROP  P05 P05_c01.jpg scan_box=1149,613,1654,774 size=700x223
2026-12-01 15:21:35 UTC  CROP  P06 P06_c01.jpg scan_box=569,855,653,918 size=700x525
2026-12-01 15:21:35 UTC  CROP  P07 P07_c01.jpg scan_box=1411,818,1667,937 size=700x325
2026-12-01 15:21:35 UTC  CROP  P07 P07_c02.jpg scan_box=1475,900,1639,1003 size=700x440
2026-12-01 15:21:35 UTC  CROP  P08 P08_c01.jpg scan_box=358,934,1170,1030 size=700x83
2026-12-01 15:21:36 UTC  CROP  P09 P09_c01.jpg scan_box=586,1012,896,1125 size=700x255
2026-12-01 15:21:36 UTC  CROP  P09 P09_c02.jpg scan_box=1034,1010,1216,1125 size=700x442
2026-12-01 15:21:36 UTC  CROP  P09 P09_c03.jpg scan_box=1308,994,1665,1128 size=700x263
2026-12-01 15:21:36 UTC  CROP  P09 P09_c04.jpg scan_box=1215,1125,1638,1333 size=700x344
2026-12-01 15:21:36 UTC  CROP  P11 P11_c01.jpg scan_box=1220,1315,1466,1392 size=700x219
2026-12-01 15:21:36 UTC  CROP  P12 P12_c01.jpg scan_box=507,1648,1039,1760 size=700x147
2026-12-01 15:21:36 UTC  CROP  P13 P13_c01.jpg scan_box=1087,1612,1324,1726 size=700x337
2026-12-01 15:21:36 UTC  CROP  P14 P14_c01.jpg scan_box=307,1843,386,1899 size=700x496 on=M01
2026-12-01 15:21:36 UTC  CROP  P15 P15_c01.jpg scan_box=1009,1756,1340,1870 size=700x241
2026-12-01 15:21:36 UTC  CROP  P16 P16_c01.jpg scan_box=1313,1769,1424,1869 size=700x631
2026-12-01 15:21:36 UTC  CROP  P17 P17_c01.jpg scan_box=910,1968,1197,2080 size=700x273
2026-12-01 15:21:36 UTC  CROP  P18 P18_c01.jpg scan_box=615,2183,836,2270 size=700x276
2026-12-01 15:21:36 UTC  CROP  P18 P18_c02.jpg scan_box=830,2165,1186,2269 size=700x204
2026-12-01 15:21:36 UTC  CROP  P19 P19_c01.jpg scan_box=48,1786,417,1947 size=700x305
2026-12-01 15:21:36 UTC  CROP  P19 P19_c02.jpg scan_box=20,1928,315,2132 size=700x484
2026-12-01 15:21:36 UTC  CROP  P19 P19_c03.jpg scan_box=31,2123,308,2272 size=700x377
2026-12-01 15:21:49 UTC  CROP  P14 P14_c02.jpg scan_box=277,1747,386,1844 size=700x623 on=G04
2026-12-01 15:21:49 UTC  CROP  P08 P08_c02.jpg scan_box=263,939,531,1047 size=700x282
2026-12-01 15:21:49 UTC  CROP  P08 P08_c03.jpg scan_box=387,916,847,1022 size=700x161
2026-12-01 15:21:49 UTC  CROP  P09 P09_c05.jpg scan_box=1041,998,1169,1128 size=689x700
2026-12-01 15:21:49 UTC  CROP  P12 P12_c02.jpg scan_box=486,1684,1039,1762 size=700x99
2026-12-01 15:21:49 UTC  CROP  P19 P19_c04.jpg scan_box=15,1994,351,2285 size=700x606 on=page.jpg
2026-12-01 15:22:36 UTC  READINGS  places=17 letters=29 seen_sha256=908d4aab6273d5d799cc593d400c5381474bdca801567396fdf89c7a515526c5
2026-12-01 15:23:37 UTC  APPLY  places=17 changed=7 page_sha256=e77a88fd19905cf45a1da5bb493033a7a26c33f43510a7312cf624e5240fde9b answers_sha256=990b7d1185de0dac95f28671d0a97fce21bae97c8b78d7a0349ec88634c5b22b unknown_commands=0
2026-12-01 15:23:49 UTC  DONE  all conditions hold
2026-12-01 15:46:30 UTC  DONE  all conditions hold
```
