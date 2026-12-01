# How the run worked: P70_07_70_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_07_70_091

Page: cote 70, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 18:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:30:27 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 18:31:31 UTC  CROP  P01 P01_c01.jpg scan_box=333,78,424,145 size=700x515
2026-12-01 18:31:31 UTC  CROP  P01 P01_c02.jpg scan_box=968,133,1271,191 size=700x134
2026-12-01 18:31:32 UTC  CROP  P01 P01_c03.jpg scan_box=962,184,1416,267 size=700x128
2026-12-01 18:31:32 UTC  CROP  P02 P02_c01.jpg scan_box=339,412,416,485 size=700x664
2026-12-01 18:31:33 UTC  CROP  P02 P02_c02.jpg scan_box=1221,401,1585,498 size=700x187
2026-12-01 18:31:33 UTC  CROP  P02 P02_c03.jpg scan_box=989,502,1482,667 size=700x234
2026-12-01 18:31:33 UTC  CROP  P03 P03_c01.jpg scan_box=351,669,428,734 size=700x591
2026-12-01 18:31:33 UTC  CROP  P04 P04_c01.jpg scan_box=1076,834,1434,919 size=700x166
2026-12-01 18:31:34 UTC  CROP  P04 P04_c02.jpg scan_box=1438,755,1674,936 size=700x537
2026-12-01 18:31:34 UTC  CROP  P05 P05_c01.jpg scan_box=536,980,1113,1139 size=700x193
2026-12-01 18:31:34 UTC  CROP  P06 P06_c01.jpg scan_box=700,1133,1077,1202 size=700x128
2026-12-01 18:31:35 UTC  CROP  P08 P08_c01.jpg scan_box=444,1378,825,1472 size=700x173
2026-12-01 18:31:35 UTC  CROP  P09 P09_c01.jpg scan_box=1156,1496,1247,1550 size=700x415
2026-12-01 18:31:35 UTC  CROP  P10 P10_c01.jpg scan_box=349,1626,1009,1684 size=700x62
2026-12-01 18:31:36 UTC  CROP  P11 P11_c01.jpg scan_box=1181,1620,1375,1709 size=700x321
2026-12-01 18:31:37 UTC  CROP  P12 P12_c01.jpg scan_box=1258,1690,1405,1744 size=700x257
2026-12-01 18:31:37 UTC  CROP  P13 P13_c01.jpg scan_box=1416,1676,1632,1746 size=700x227
2026-12-01 18:31:38 UTC  CROP  P15 P15_c01.jpg scan_box=485,2053,754,2164 size=700x289
2026-12-01 18:31:39 UTC  CROP  P17 P17_c01.jpg scan_box=7,2270,128,2354 size=700x486 on=page.jpg
2026-12-01 18:32:29 UTC  READINGS  places=15 letters=28 seen_sha256=68e62ca281e18f493a377cbc30eeeab8ede1611feb465001c387505c9e0d0d39
2026-12-01 18:32:56 UTC  CROP  P17 P17_c02.jpg scan_box=1538,843,1663,921 size=700x437 on=G03
2026-12-01 18:35:46 UTC  APPLY  places=15 changed=7 page_sha256=684aee34666a3eeb6fe238e04498d3d03fcafd91e2ca0e233a5c88559f8f7098 answers_sha256=88e3f24871f21dfdc3705f358a00e94b5a219758291c9689a61d71e2db9bcca1 unknown_commands=0
2026-12-01 18:35:46 UTC  DONE  all conditions hold
```
