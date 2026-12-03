# How the run worked: Q83_08_83_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_08_83_007

Page: cote 83, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:45 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=32
2026-12-03 15:36:02 UTC  CROP  P01 P01_c01.jpg scan_box=964,206,1347,273 size=700x122
2026-12-03 15:36:03 UTC  CROP  P02 P02_c01.jpg scan_box=1069,231,1510,269 size=700x60
2026-12-03 15:36:03 UTC  CROP  P09 P09_c01.jpg scan_box=931,754,1118,806 size=700x195
2026-12-03 15:36:04 UTC  CROP  P10 P10_c01.jpg scan_box=1292,751,1472,802 size=700x198
2026-12-03 15:36:04 UTC  CROP  P13 P13_c01.jpg scan_box=948,895,1108,973 size=700x341
2026-12-03 15:36:05 UTC  CROP  P15 P15_c01.jpg scan_box=435,1276,690,1355 size=700x217
2026-12-03 15:36:05 UTC  CROP  P21 P21_c01.jpg scan_box=577,1513,667,1567 size=700x420
2026-12-03 15:36:05 UTC  CROP  P23 P23_c01.jpg scan_box=204,1661,561,1722 size=700x120
2026-12-03 15:36:06 UTC  CROP  P25 P25_c01.jpg scan_box=436,1720,1110,1766 size=700x48
2026-12-03 15:36:06 UTC  CROP  P27 P27_c01.jpg scan_box=667,1810,1186,1899 size=700x120
2026-12-03 15:36:06 UTC  CROP  P29 P29_c01.jpg scan_box=630,1933,719,1977 size=700x346
2026-12-03 15:36:07 UTC  CROP  P30 P30_c01.jpg scan_box=821,1911,904,1979 size=700x573
2026-12-03 15:36:07 UTC  CROP  P31 P31_c01.jpg scan_box=1303,1917,1663,1981 size=700x124
2026-12-03 15:37:52 UTC  READINGS  places=13 letters=13 seen_sha256=07d9ebce6aa42205a7574c4448b55169218ff66361e055c9a209af16e2e0b20b
2026-12-03 15:40:12 UTC  CROP  X01 X01_c01.jpg scan_box=1426,174,1584,223 size=700x217 on=G01
2026-12-03 15:40:12 UTC  CROP  X02 X02_c01.jpg scan_box=736,781,912,865 size=700x334 on=G03
2026-12-03 15:41:17 UTC  APPLY  places=13 changed=13 page_sha256=ebf588375163f0543e714922e24fbd1fc9af3d305c3ddef949a8acf37cbf7eba answers_sha256=61b705d3041ee448c986177b042025569d391a782b553e91cf831612a397c66d unknown_commands=0
2026-12-03 15:41:17 UTC  DONE  all conditions hold
2026-12-03 15:50:17 UTC  DONE  all conditions hold
```
