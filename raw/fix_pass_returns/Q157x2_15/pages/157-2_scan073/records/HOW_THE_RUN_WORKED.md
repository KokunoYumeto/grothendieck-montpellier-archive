# How the run worked: Q157x2_15_157-2_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_15_157-2_073

Page: cote 157-2, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:06 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=22
2026-12-03 15:32:47 UTC  CROP  P03 P03_c01.jpg scan_box=1466,69,1571,149 size=700x533
2026-12-03 15:32:47 UTC  CROP  P06 P06_c01.jpg scan_box=1313,180,1481,254 size=700x308
2026-12-03 15:32:47 UTC  CROP  P09 P09_c01.jpg scan_box=920,662,1270,755 size=700x186
2026-12-03 15:32:47 UTC  CROP  P10 P10_c01.jpg scan_box=940,782,1222,853 size=700x176
2026-12-03 15:32:48 UTC  CROP  P13 P13_c01.jpg scan_box=1150,1139,1304,1208 size=700x314
2026-12-03 15:32:48 UTC  CROP  P14 P14_c01.jpg scan_box=343,1294,601,1493 size=700x540
2026-12-03 15:32:48 UTC  CROP  P22 P22_c01.jpg scan_box=884,2242,1060,2339 size=700x386
2026-12-03 15:32:48 UTC  CROP  P23 P23_c01.jpg scan_box=3,390,601,1075 size=611x700 on=page.jpg
2026-12-03 15:32:49 UTC  CROP  P24 P24_c01.jpg scan_box=3,1341,501,2027 size=508x700 on=page.jpg
2026-12-03 15:32:49 UTC  CROP  X01 X01_c01.jpg scan_box=786,20,937,155 size=700x626 on=G01
2026-12-03 15:32:49 UTC  CROP  X02 X02_c01.jpg scan_box=1238,2108,1356,2185 size=700x457 on=G06
2026-12-03 15:34:39 UTC  READINGS  places=9 letters=9 seen_sha256=635dda34e081ee14dba1477d057cc9874633457a81aa041919e7c128220f8c75
2026-12-03 15:36:02 UTC  CROP  P02 P02_c01.jpg scan_box=1032,64,1406,159 size=700x178
2026-12-03 15:40:12 UTC  APPLY  places=9 changed=9 page_sha256=e17423ca654df3597e6c85ac1be20e5d01fce6c6b751b652164ed8f4dfb3139c answers_sha256=e162960ddbc8d26783b33c51b194689b90ff397776abacd8d3bf68f88c947984 unknown_commands=0
2026-12-03 15:40:12 UTC  DONE  all conditions hold
```
