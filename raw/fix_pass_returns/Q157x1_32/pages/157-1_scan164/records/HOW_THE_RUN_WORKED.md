# How the run worked: Q157x1_32_157-1_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_32_157-1_164

Page: cote 157-1, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:13 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=27
2026-12-03 15:46:52 UTC  CROP  P01 P01_c01.jpg scan_box=359,51,517,124 size=700x323
2026-12-03 15:46:52 UTC  CROP  P03 P03_c01.jpg scan_box=950,114,1051,198 size=700x582
2026-12-03 15:46:52 UTC  CROP  P04 P04_c01.jpg scan_box=499,211,742,276 size=700x187
2026-12-03 15:46:53 UTC  CROP  P05 P05_c01.jpg scan_box=1577,178,1659,271 size=617x700
2026-12-03 15:46:53 UTC  CROP  P07 P07_c01.jpg scan_box=1323,239,1474,328 size=700x413
2026-12-03 15:46:53 UTC  CROP  P09 P09_c01.jpg scan_box=750,413,901,502 size=700x413
2026-12-03 15:46:53 UTC  CROP  P14 P14_c01.jpg scan_box=1292,909,1459,1020 size=700x465
2026-12-03 15:46:54 UTC  CROP  P18 P18_c01.jpg scan_box=984,1314,1566,1472 size=700x190
2026-12-03 15:46:54 UTC  CROP  P19 P19_c01.jpg scan_box=663,1410,1615,1582 size=700x126
2026-12-03 15:46:54 UTC  CROP  P26 P26_c01.jpg scan_box=637,1992,1275,2144 size=700x167
2026-12-03 15:46:55 UTC  CROP  P27 P27_c01.jpg scan_box=436,2240,1280,2347 size=700x89
2026-12-03 15:47:30 UTC  READINGS  places=11 letters=11 seen_sha256=7981ff9050590de71268102cd1355d77e32a27117d0901c10331986d2a2534a8
2026-12-03 15:47:47 UTC  CROP  X01 X01_c01.jpg scan_box=329,210,498,281 size=700x294 on=G01
2026-12-03 15:47:47 UTC  CROP  X02 X02_c01.jpg scan_box=462,434,676,549 size=700x376 on=G02
2026-12-03 15:50:10 UTC  APPLY  places=11 changed=10 page_sha256=0a89e6e7033e431bf13c9f2c6aab939570e3e66f69f2a933221b481e1ecfddfe answers_sha256=5bd78fc83fd4586f6824aff3053b24a3f2113936a75c5477c1936de9b8b93e91 unknown_commands=0
2026-12-03 15:50:10 UTC  DONE  all conditions hold
2026-12-03 15:57:43 UTC  DONE  all conditions hold
```
