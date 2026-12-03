# How the run worked: Q157x1_02_157-1_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_02_157-1_010

Page: cote 157-1, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 18:27:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:48 UTC  PLACES  places=8 pictures=8 his=0 placed_by_map=17
2026-12-03 18:22:12 UTC  CROP  P05 P05_c01.jpg scan_box=255,303,531,397 size=700x238
2026-12-03 18:22:12 UTC  CROP  P08 P08_c01.jpg scan_box=248,417,377,477 size=700x326
2026-12-03 18:22:12 UTC  CROP  P11 P11_c01.jpg scan_box=471,534,685,624 size=700x294
2026-12-03 18:22:12 UTC  CROP  P13 P13_c01.jpg scan_box=993,804,1221,890 size=700x264
2026-12-03 18:22:12 UTC  CROP  P15 P15_c01.jpg scan_box=651,1656,1039,1786 size=700x235
2026-12-03 18:22:13 UTC  CROP  P17 P17_c01.jpg scan_box=705,2085,1055,2168 size=700x166
2026-12-03 18:22:13 UTC  CROP  P19 P19_c01.jpg scan_box=15,698,467,1237 size=587x700 on=page.jpg
2026-12-03 18:22:13 UTC  CROP  P19 P19_c02.jpg scan_box=175,315,670,834 size=668x700 on=page.jpg
2026-12-03 18:22:13 UTC  CROP  P19 P19_c03.jpg scan_box=319,147,678,598 size=557x700 on=page.jpg
2026-12-03 18:22:13 UTC  CROP  P21 P21_c01.jpg scan_box=19,993,427,1616 size=458x700 on=page.jpg
2026-12-03 18:22:14 UTC  CROP  P21 P21_c02.jpg scan_box=191,566,698,1117 size=644x700 on=page.jpg
2026-12-03 18:23:46 UTC  READINGS  places=8 letters=8 seen_sha256=b4a3eb0352284158575f72b7a770b0f2d8398076f97f41f8861ba3cfad8b4b73
2026-12-03 18:25:09 UTC  CROP  X01 X01_c01.jpg scan_box=1148,1224,1333,1303 size=700x299 on=G04
2026-12-03 18:25:09 UTC  CROP  P20 P20_c01.jpg scan_box=1403,793,1667,1013 size=700x583 on=page.jpg
2026-12-03 18:25:09 UTC  CROP  P22 P22_c01.jpg scan_box=1399,1272,1667,1456 size=700x481 on=page.jpg
2026-12-03 18:27:59 UTC  APPLY  places=8 changed=7 page_sha256=b73eae8e2b924f87e0f1ecf1fe1414db61e1e96eeba822bd1645e1651171dd25 answers_sha256=b60b995af68cc7c5e0818c87b4baf37deeb00b8c2077630a6944b5b762070160 unknown_commands=0
2026-12-03 18:27:59 UTC  DONE  all conditions hold
```
