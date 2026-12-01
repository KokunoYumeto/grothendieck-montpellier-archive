# How the run worked: R83_08_83_122

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R83_08_83_122

Page: cote 83, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 18:12:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:06:46 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=12
2026-12-01 18:07:32 UTC  CROP  P01 P01_c01.jpg scan_box=295,68,543,161 size=700x262
2026-12-01 18:07:32 UTC  CROP  P02 P02_c01.jpg scan_box=989,106,1075,211 size=573x700
2026-12-01 18:07:33 UTC  CROP  P03 P03_c01.jpg scan_box=1192,131,1617,224 size=700x153
2026-12-01 18:07:33 UTC  CROP  P06 P06_c01.jpg scan_box=776,362,1073,462 size=700x236
2026-12-01 18:07:33 UTC  CROP  P07 P07_c01.jpg scan_box=1250,352,1650,466 size=700x200
2026-12-01 18:07:34 UTC  CROP  P08 P08_c01.jpg scan_box=491,480,808,592 size=700x247
2026-12-01 18:07:34 UTC  CROP  P11 P11_c01.jpg scan_box=1278,455,1521,548 size=700x268
2026-12-01 18:07:35 UTC  CROP  P11 P11_c02.jpg scan_box=269,535,599,713 size=700x378
2026-12-01 18:07:35 UTC  CROP  P13 P13_c01.jpg scan_box=485,1055,1047,1275 size=700x274
2026-12-01 18:07:36 UTC  CROP  P14 P14_c01.jpg scan_box=916,1353,1002,1429 size=700x619
2026-12-01 18:07:36 UTC  CROP  P15 P15_c01.jpg scan_box=248,1500,858,1606 size=700x122
2026-12-01 18:07:36 UTC  CROP  P17 P17_c01.jpg scan_box=485,1613,1206,1740 size=700x123
2026-12-01 18:07:36 UTC  CROP  P17 P17_c02.jpg scan_box=977,1697,1644,1850 size=700x161
2026-12-01 18:07:37 UTC  CROP  P18 P18_c01.jpg scan_box=602,2096,912,2215 size=700x269
2026-12-01 18:08:27 UTC  READINGS  places=12 letters=23 seen_sha256=b74a6ed59802b6b1f6c27357245bce7f8c2b214ee670d9b160866bc83caef2e3
2026-12-01 18:10:41 UTC  APPLY  places=12 changed=2 page_sha256=226d0797c008658245112bb78b738f757d1b8da53b9062d867a58d48969bbe71 answers_sha256=7d4786e0663928db67bf494d4a2f139445811897a2c676175ba6e0a17067528d unknown_commands=0
2026-12-01 18:10:42 UTC  DONE  all conditions hold
2026-12-01 18:12:21 UTC  DONE  all conditions hold
```
