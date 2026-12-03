# How the run worked: Q157x1_23_157-1_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_23_157-1_114

Page: cote 157-1, scan 114. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.96)), P02 (none (G01 x0.96)).

## The log

```
2026-12-03 15:44:11 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-03 15:45:43 UTC  CROP  P03 P03_c01.jpg scan_box=645,211,746,289 size=700x541
2026-12-03 15:45:44 UTC  CROP  P04 P04_c01.jpg scan_box=390,298,526,369 size=700x365
2026-12-03 15:45:44 UTC  CROP  P05 P05_c01.jpg scan_box=790,268,978,342 size=700x276
2026-12-03 15:45:44 UTC  CROP  P06 P06_c01.jpg scan_box=890,348,981,427 size=700x608
2026-12-03 15:45:44 UTC  CROP  P09 P09_c01.jpg scan_box=1403,642,1612,712 size=700x234
2026-12-03 15:45:45 UTC  CROP  P10 P10_c01.jpg scan_box=515,742,907,832 size=700x161
2026-12-03 15:45:45 UTC  CROP  P12 P12_c01.jpg scan_box=969,811,1085,889 size=700x471
2026-12-03 15:45:45 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1127,1431,1238 size=700x202
2026-12-03 15:45:45 UTC  CROP  P17 P17_c01.jpg scan_box=1430,1820,1659,1915 size=700x290
2026-12-03 15:45:46 UTC  CROP  P18 P18_c01.jpg scan_box=808,1944,920,2033 size=700x556
2026-12-03 15:45:46 UTC  CROP  P19 P19_c01.jpg scan_box=1013,1925,1178,2008 size=700x352
2026-12-03 15:45:46 UTC  CROP  P22 P22_c01.jpg scan_box=476,2244,763,2344 size=700x244
2026-12-03 15:45:46 UTC  CROP  X01 X01_c01.jpg scan_box=1476,339,1643,424 size=700x356 on=G01
2026-12-03 15:45:47 UTC  CROP  X02 X02_c01.jpg scan_box=1383,787,1618,868 size=700x241 on=G02
2026-12-03 15:45:47 UTC  CROP  X03 X03_c01.jpg scan_box=1325,862,1586,957 size=700x255 on=G02
2026-12-03 15:45:47 UTC  CROP  X04 X04_c01.jpg scan_box=752,1861,992,1963 size=700x298 on=G04
2026-12-03 15:45:47 UTC  CROP  X05 X05_c01.jpg scan_box=1018,1928,1178,2000 size=700x315 on=G04
2026-12-03 15:45:48 UTC  CROP  X06 X06_c01.jpg scan_box=1366,1900,1583,1996 size=700x310 on=G04
2026-12-03 15:46:45 UTC  READINGS  places=14 letters=14 seen_sha256=e445530888f77fd5700bb60ffbfd95abc6a68d1bbbc2009769d59cec20ea04e1
2026-12-03 15:47:47 UTC  CROP  X07 X07_c01.jpg scan_box=1384,706,1610,791 size=700x263 on=G02
2026-12-03 15:47:47 UTC  CROP  X08 X08_c01.jpg scan_box=749,1709,985,1810 size=700x300 on=G04
2026-12-03 15:49:02 UTC  APPLY  places=14 changed=21 page_sha256=9fbf470e793750ce6318108411f59bf57cfa4cd9a141ddcdef772aaca117ceac answers_sha256=77aee10ed55c83538040f26b6ddae0ae52917be2edee02baad983b48cafbaac1 unknown_commands=0
2026-12-03 15:49:02 UTC  DONE  all conditions hold
```
