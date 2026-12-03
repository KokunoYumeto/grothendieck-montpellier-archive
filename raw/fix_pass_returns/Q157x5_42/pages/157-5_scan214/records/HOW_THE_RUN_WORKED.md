# How the run worked: Q157x5_42_157-5_214

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_42_157-5_214

Page: cote 157-5, scan 214. Written by tools/done.py from out/progress.log, 2026-12-03 18:36:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:02 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=21
2026-12-03 18:27:21 UTC  CROP  P03 P03_c01.jpg scan_box=51,390,724,563 size=700x180
2026-12-03 18:27:21 UTC  CROP  P05 P05_c01.jpg scan_box=1187,416,1613,543 size=700x209
2026-12-03 18:27:21 UTC  CROP  P07 P07_c01.jpg scan_box=256,1220,478,1301 size=700x255
2026-12-03 18:27:21 UTC  CROP  P08 P08_c01.jpg scan_box=1368,1081,1512,1148 size=700x326
2026-12-03 18:27:21 UTC  CROP  P09 P09_c01.jpg scan_box=505,1276,617,1350 size=700x462
2026-12-03 18:27:22 UTC  CROP  P11 P11_c01.jpg scan_box=1190,1166,1297,1268 size=700x667
2026-12-03 18:27:22 UTC  CROP  P12 P12_c01.jpg scan_box=249,1358,601,1468 size=700x219
2026-12-03 18:27:22 UTC  CROP  P13 P13_c01.jpg scan_box=1054,1286,1667,1447 size=700x184 on=G03
2026-12-03 18:27:22 UTC  CROP  P14 P14_c01.jpg scan_box=1144,1412,1389,1520 size=700x309 on=G03
2026-12-03 18:27:22 UTC  CROP  P14 P14_c02.jpg scan_box=1400,1378,1673,1490 size=700x287 on=G03
2026-12-03 18:27:23 UTC  CROP  P15 P15_c01.jpg scan_box=238,1633,777,1822 size=700x245 on=G03
2026-12-03 18:27:23 UTC  CROP  P16 P16_c01.jpg scan_box=1169,1649,1501,1752 size=700x217
2026-12-03 18:27:23 UTC  CROP  P17 P17_c01.jpg scan_box=241,1907,357,2012 size=700x634
2026-12-03 18:27:23 UTC  CROP  P19 P19_c01.jpg scan_box=568,1952,752,2148 size=657x700
2026-12-03 18:27:23 UTC  CROP  P19 P19_c02.jpg scan_box=758,1887,1143,1992 size=700x191
2026-12-03 18:29:31 UTC  READINGS  places=13 letters=13 seen_sha256=1fcd526eb6c759cced65e86eabf3e2e3c1aa90837a71e06f7034e88ba244a185
2026-12-03 18:30:47 UTC  CROP  X01 X01_c01.jpg scan_box=780,422,1267,519 size=700x139 on=G01
2026-12-03 18:30:47 UTC  CROP  P14 P14_c03.jpg scan_box=1490,1401,1612,1464 size=700x361 on=G03
2026-12-03 18:33:13 UTC  CROP-REFUSED  X01 used=17 cap=17
2026-12-03 18:33:22 UTC  CROP  X02 X02_c01.jpg scan_box=660,1767,768,1838 size=700x460 on=G03
2026-12-03 18:35:49 UTC  APPLY  places=13 changed=12 page_sha256=ca5e398a1c69e73dbafcebf0b48e65afa2d1e49847bc6ce24006c4dd8b126e1b answers_sha256=d68d9220d9251f109273391be0d89d28e3c53c3bea95a4554ac605aaf595e6b1 unknown_commands=0
2026-12-03 18:35:49 UTC  DONE  all conditions hold
2026-12-03 18:36:22 UTC  DONE  all conditions hold
```
