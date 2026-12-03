# How the run worked: Q157x2_26_157-2_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_26_157-2_129

Page: cote 157-2, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:39 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=26
2026-12-03 15:43:42 UTC  CROP  P02 P02_c01.jpg scan_box=390,95,618,171 size=700x233
2026-12-03 15:43:42 UTC  CROP  P04 P04_c01.jpg scan_box=244,359,548,467 size=700x249
2026-12-03 15:43:43 UTC  CROP  P06 P06_c01.jpg scan_box=603,433,944,548 size=700x236
2026-12-03 15:43:44 UTC  CROP  P07 P07_c01.jpg scan_box=495,545,617,628 size=700x476
2026-12-03 15:43:44 UTC  CROP  P10 P10_c01.jpg scan_box=635,863,747,954 size=700x569
2026-12-03 15:43:45 UTC  CROP  P13 P13_c01.jpg scan_box=1164,1110,1499,1230 size=700x251
2026-12-03 15:43:46 UTC  CROP  P17 P17_c01.jpg scan_box=649,1434,1044,1547 size=700x200
2026-12-03 15:43:46 UTC  CROP  P18 P18_c01.jpg scan_box=804,1488,1238,1617 size=700x208
2026-12-03 15:43:47 UTC  CROP  P18 P18_c02.jpg scan_box=1374,1450,1666,1550 size=700x240
2026-12-03 15:43:47 UTC  CROP  P19 P19_c01.jpg scan_box=590,1596,718,1674 size=700x427
2026-12-03 15:43:48 UTC  CROP  P21 P21_c01.jpg scan_box=618,1787,1000,1916 size=700x236 on=G04
2026-12-03 15:43:48 UTC  CROP  P22 P22_c01.jpg scan_box=839,1863,1008,1944 size=700x336
2026-12-03 15:43:49 UTC  CROP  P26 P26_c01.jpg scan_box=1246,2079,1403,2237 size=696x700
2026-12-03 15:43:49 UTC  CROP  P27 P27_c01.jpg scan_box=15,1124,430,1480 size=700x600 on=page.jpg
2026-12-03 15:43:50 UTC  CROP  P03 P03_c01.jpg scan_box=1177,149,1423,242 size=700x265
2026-12-03 15:44:49 UTC  READINGS  places=13 letters=13 seen_sha256=7a54672e7ce2071cf8ce2e93b7656b17251fbdb0c372336d1b1b2e7a587e28fc
2026-12-03 15:46:31 UTC  CROP  X01 X01_c01.jpg scan_box=890,340,1024,407 size=700x350 on=G01
2026-12-03 15:46:31 UTC  CROP  X02 X02_c01.jpg scan_box=1340,1204,1644,1314 size=700x253 on=G03
2026-12-03 15:46:32 UTC  CROP  X03 X03_c01.jpg scan_box=475,1364,810,1480 size=700x242 on=G03
2026-12-03 15:46:33 UTC  CROP  X04 X04_c01.jpg scan_box=1412,1535,1617,1625 size=700x307 on=G03
2026-12-03 15:46:34 UTC  CROP  X05 X05_c01.jpg scan_box=658,2101,1019,2214 size=700x219 on=G04
2026-12-03 15:48:58 UTC  APPLY  places=13 changed=18 page_sha256=7de4cdbf4f7a8be9f05f39dcf3c34df253abf3dda96d05ee31c1f9fe668d9e95 answers_sha256=792316f015ece5b93a855a2197801948f50ddbdc69f5ed462d95069c268ce87e unknown_commands=0
2026-12-03 15:48:58 UTC  DONE  all conditions hold
```
