# How the run worked: Q157x4_13_157-4_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_13_157-4_062

Page: cote 157-4, scan 62. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:24 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 15:28:36 UTC  CROP  P01 P01_c01.jpg scan_box=1100,175,1663,281 size=700x132
2026-12-03 15:28:36 UTC  CROP  P02 P02_c01.jpg scan_box=770,363,1043,452 size=700x228
2026-12-03 15:28:36 UTC  CROP  P03 P03_c01.jpg scan_box=758,526,970,623 size=700x320
2026-12-03 15:28:37 UTC  CROP  P04 P04_c01.jpg scan_box=521,805,970,942 size=700x214
2026-12-03 15:28:37 UTC  CROP  P04 P04_c02.jpg scan_box=1079,742,1556,911 size=700x248
2026-12-03 15:28:37 UTC  CROP  P07 P07_c01.jpg scan_box=659,1346,830,1435 size=700x364
2026-12-03 15:28:37 UTC  CROP  P09 P09_c01.jpg scan_box=454,1490,559,1572 size=700x547
2026-12-03 15:28:37 UTC  CROP  P10 P10_c01.jpg scan_box=410,1564,603,1674 size=700x399
2026-12-03 15:28:38 UTC  CROP  P11 P11_c01.jpg scan_box=191,1680,414,1790 size=700x345
2026-12-03 15:28:38 UTC  CROP  P13 P13_c01.jpg scan_box=354,1777,480,1880 size=700x572
2026-12-03 15:28:38 UTC  CROP  P17 P17_c01.jpg scan_box=657,2219,948,2299 size=700x192
2026-12-03 15:29:37 UTC  CROP  P18 P18_c01.jpg scan_box=7,1872,422,2331 size=633x700 on=page.jpg
2026-12-03 15:29:38 UTC  CROP  P18 P18_c02.jpg scan_box=346,1589,729,2056 size=574x700 on=page.jpg
2026-12-03 15:30:25 UTC  CROP  P18 P18_c03.jpg scan_box=11,1613,705,2311 size=696x700 on=page.jpg
2026-12-03 15:31:58 UTC  READINGS  places=11 letters=11 seen_sha256=41902ca0e56e640bd846530f3dbe6da1367dc7aa09650204391b23b3bd8c0a7d
2026-12-03 15:35:56 UTC  APPLY  places=11 changed=9 page_sha256=b7e027a30b7ec3301ee8d73d254efc4e3c5e5061343c2696555e73dd503b367e answers_sha256=909b085d90dbe1020c99a98afca28f3ceddfc7a5bd9b1f1293ddaefbdecc79f2 unknown_commands=0
2026-12-03 15:35:56 UTC  DONE  all conditions hold
```
