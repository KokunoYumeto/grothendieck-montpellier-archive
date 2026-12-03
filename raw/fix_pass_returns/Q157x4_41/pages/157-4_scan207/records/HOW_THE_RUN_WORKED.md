# How the run worked: Q157x4_41_157-4_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_41_157-4_207

Page: cote 157-4, scan 207. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:05 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 20:43:17 UTC  CROP  P03 P03_c01.jpg scan_box=1500,188,1629,271 size=700x450
2026-12-03 20:43:18 UTC  CROP  P04 P04_c01.jpg scan_box=986,279,1136,361 size=700x383
2026-12-03 20:43:18 UTC  CROP  P05 P05_c01.jpg scan_box=394,408,537,487 size=700x387
2026-12-03 20:43:18 UTC  CROP  P07 P07_c01.jpg scan_box=587,529,799,644 size=700x380 on=G01
2026-12-03 20:43:18 UTC  CROP  P10 P10_c01.jpg scan_box=982,763,1408,906 size=700x235
2026-12-03 20:43:18 UTC  CROP  P13 P13_c01.jpg scan_box=1118,1498,1622,1618 size=700x167
2026-12-03 20:43:18 UTC  CROP  P14 P14_c01.jpg scan_box=261,1694,536,1851 size=700x400
2026-12-03 20:43:18 UTC  CROP  P16 P16_c01.jpg scan_box=1455,1816,1668,1904 size=700x289
2026-12-03 20:43:18 UTC  CROP  P16 P16_c02.jpg scan_box=329,2064,513,2144 size=700x304 on=G05
2026-12-03 20:43:18 UTC  CROP  X01 X01_c01.jpg scan_box=559,2260,899,2344 size=700x173 on=G05
2026-12-03 20:43:18 UTC  CROP  X02 X02_c01.jpg scan_box=547,477,669,551 size=700x425 on=G01
2026-12-03 20:43:33 UTC  READINGS  places=8 letters=8 seen_sha256=084a47da069ac730deffb671799c330dbc666aa2cefe41e50f970c3a6093c701
2026-12-03 20:44:05 UTC  APPLY  places=8 changed=5 page_sha256=c76faacc3b964c826f635a8f23ad8211c57b952f9bf444d379986a6aed1793cb answers_sha256=db9fdfedcc744f5fb18adfb18adfe30096260b4a3c6d331846cf851dba59e5ea unknown_commands=0
2026-12-03 20:44:05 UTC  DONE  all conditions hold
2026-12-03 20:45:39 UTC  DONE  all conditions hold
```
