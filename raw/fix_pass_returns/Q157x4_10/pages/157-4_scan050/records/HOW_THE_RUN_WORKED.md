# How the run worked: Q157x4_10_157-4_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_10_157-4_050

Page: cote 157-4, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:14:04 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-03 16:15:43 UTC  CROP  P01 P01_c01.jpg scan_box=687,131,953,206 size=700x197
2026-12-03 16:15:44 UTC  CROP  P02 P02_c01.jpg scan_box=798,212,936,283 size=700x360
2026-12-03 16:15:44 UTC  CROP  P03 P03_c01.jpg scan_box=207,319,436,392 size=700x223
2026-12-03 16:15:44 UTC  CROP  P04 P04_c01.jpg scan_box=617,286,952,375 size=700x186
2026-12-03 16:15:44 UTC  CROP  P05 P05_c01.jpg scan_box=221,420,430,486 size=700x221
2026-12-03 16:15:44 UTC  CROP  P06 P06_c01.jpg scan_box=1039,352,1281,455 size=700x298
2026-12-03 16:15:44 UTC  CROP  P07 P07_c01.jpg scan_box=1183,431,1638,530 size=700x152
2026-12-03 16:15:45 UTC  CROP  P09 P09_c01.jpg scan_box=582,650,1187,759 size=700x126
2026-12-03 16:15:45 UTC  CROP  P09 P09_c02.jpg scan_box=1178,622,1452,727 size=700x268
2026-12-03 16:15:45 UTC  CROP  P11 P11_c01.jpg scan_box=462,1157,708,1289 size=700x376
2026-12-03 16:15:45 UTC  CROP  P12 P12_c01.jpg scan_box=433,1341,680,1423 size=700x232
2026-12-03 16:15:45 UTC  CROP  P14 P14_c01.jpg scan_box=1293,1560,1411,1642 size=700x486
2026-12-03 16:15:45 UTC  CROP  P15 P15_c01.jpg scan_box=953,1907,1306,1994 size=700x173
2026-12-03 16:15:46 UTC  CROP  P16 P16_c01.jpg scan_box=1428,2134,1631,2208 size=700x255
2026-12-03 16:17:57 UTC  CROP  P07 P07_c02.jpg scan_box=1494,442,1608,528 size=700x528
2026-12-03 16:17:58 UTC  READINGS  places=13 letters=13 seen_sha256=f972eb34d9116bbfc4d2084233fa9a2971384e7ec0d979d50eb3398ae1f33b27
2026-12-03 16:20:12 UTC  CROP  P03 P03_c02.jpg scan_box=1472,188,1639,282 size=700x394
2026-12-03 16:20:12 UTC  CROP  X01 X01_c01.jpg scan_box=349,220,473,307 size=700x491 on=G01
2026-12-03 16:21:55 UTC  APPLY  places=13 changed=13 page_sha256=776bbc4e1f5dafe94d4fb89d3abbc8f98547f7de12ea3a662df3234b9c7689a5 answers_sha256=a619a1092bf7b1b63730bcb6258e87e3f788102ee35138569660ccdf0ce1ce08 unknown_commands=0
2026-12-03 16:21:55 UTC  DONE  all conditions hold
```
