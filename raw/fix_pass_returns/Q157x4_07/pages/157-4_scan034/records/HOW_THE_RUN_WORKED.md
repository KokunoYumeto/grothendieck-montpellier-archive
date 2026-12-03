# How the run worked: Q157x4_07_157-4_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_07_157-4_034

Page: cote 157-4, scan 34. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:41 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-03 20:41:54 UTC  CROP  P01 P01_c01.jpg scan_box=1510,331,1674,401 size=700x299
2026-12-03 20:41:54 UTC  CROP  P02 P02_c01.jpg scan_box=1097,374,1439,458 size=700x172
2026-12-03 20:41:54 UTC  CROP  P02 P02_c02.jpg scan_box=1366,375,1677,474 size=700x223
2026-12-03 20:41:54 UTC  CROP  P03 P03_c01.jpg scan_box=459,422,571,512 size=700x562
2026-12-03 20:41:54 UTC  CROP  P04 P04_c01.jpg scan_box=1177,399,1376,489 size=700x317
2026-12-03 20:41:54 UTC  CROP  P05 P05_c01.jpg scan_box=1090,469,1425,578 size=700x228
2026-12-03 20:41:54 UTC  CROP  P07 P07_c01.jpg scan_box=1024,1039,1329,1124 size=700x195
2026-12-03 20:41:55 UTC  CROP  P08 P08_c01.jpg scan_box=230,1412,434,1621 size=683x700
2026-12-03 20:41:55 UTC  CROP  P08 P08_c02.jpg scan_box=540,1434,1200,1623 size=700x200
2026-12-03 20:41:55 UTC  CROP  P09 P09_c01.jpg scan_box=224,2016,684,2217 size=700x306 on=page.jpg
2026-12-03 20:41:55 UTC  CROP  P10 P10_c01.jpg scan_box=252,2216,688,2341 size=700x201 on=page.jpg
2026-12-03 20:41:55 UTC  CROP  P11 P11_c01.jpg scan_box=23,1870,339,2334 size=477x700
2026-12-03 20:41:55 UTC  CROP  P11 P11_c02.jpg scan_box=226,1820,617,2228 size=671x700
2026-12-03 20:41:55 UTC  CROP  P11 P11_c03.jpg scan_box=556,1624,1065,1961 size=700x463 on=page.jpg
2026-12-03 20:42:15 UTC  READINGS  places=10 letters=10 seen_sha256=12b17dd20b5234d498f84dfec10486220ca90b38298694e7980e97fe5e26aa82
2026-12-03 20:42:55 UTC  APPLY  places=10 changed=8 page_sha256=2f3ec0dad9099945dc3f5ad28bb1963c5f3ae547fba27921b8769d89c0449bd0 answers_sha256=cfc5904d11eb3fd4842f619ad13346b90c2b1c6d0d40ec56062d0220454e7ed2 unknown_commands=0
2026-12-03 20:42:56 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
