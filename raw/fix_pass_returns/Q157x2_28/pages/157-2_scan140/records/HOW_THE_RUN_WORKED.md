# How the run worked: Q157x2_28_157-2_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_28_157-2_140

Page: cote 157-2, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:19:38 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 18:20:43 UTC  CROP  P01 P01_c01.jpg scan_box=545,61,838,168 size=700x256
2026-12-03 18:20:43 UTC  CROP  P01 P01_c02.jpg scan_box=829,50,1054,164 size=700x355
2026-12-03 18:20:43 UTC  CROP  P02 P02_c01.jpg scan_box=586,424,1222,509 size=700x94 on=G02
2026-12-03 18:20:44 UTC  CROP  P03 P03_c01.jpg scan_box=957,475,1042,529 size=700x445
2026-12-03 18:20:44 UTC  CROP  P04 P04_c01.jpg scan_box=1528,466,1662,536 size=700x366
2026-12-03 18:20:44 UTC  CROP  P05 P05_c01.jpg scan_box=1020,777,1188,891 size=700x475
2026-12-03 18:20:44 UTC  CROP  P09 P09_c01.jpg scan_box=714,1748,1331,1865 size=700x133
2026-12-03 18:20:44 UTC  CROP  P09 P09_c02.jpg scan_box=1317,1742,1639,1835 size=700x202
2026-12-03 18:20:44 UTC  CROP  P10 P10_c01.jpg scan_box=576,1939,659,2019 size=700x675
2026-12-03 18:20:44 UTC  CROP  P12 P12_c01.jpg scan_box=1399,989,1576,1126 size=700x542 on=G03
2026-12-03 18:21:46 UTC  READINGS  places=8 letters=8 seen_sha256=fb393206706b0606ee19bf992426544cfcebbe4640996262d4a342af350f3b60
2026-12-03 18:23:19 UTC  CROP  P09 P09_c03.jpg scan_box=212,1864,443,1963 size=700x300
2026-12-03 18:24:26 UTC  APPLY  places=8 changed=6 page_sha256=c171ccd2d16f040f797811aea35a3eb0caa574ca307fe482b420ed843d760e4e answers_sha256=c3efc4c45a0c9222a4088edb917041dea00a7cda278b0dcf6993cb47ea8e27fc unknown_commands=0
2026-12-03 18:24:26 UTC  DONE  all conditions hold
```
