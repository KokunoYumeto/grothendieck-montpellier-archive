# How the run worked: Q156x8_15_156-8_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_15_156-8_075

Page: cote 156-8, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:11:17 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-03 15:12:40 UTC  CROP  P01 P01_c01.jpg scan_box=754,71,1118,237 size=700x319
2026-12-03 15:12:41 UTC  CROP  P01 P01_c02.jpg scan_box=765,204,1094,298 size=700x200
2026-12-03 15:12:41 UTC  CROP  P03 P03_c01.jpg scan_box=1159,317,1470,399 size=700x185
2026-12-03 15:12:42 UTC  CROP  P04 P04_c01.jpg scan_box=1307,377,1508,463 size=700x300
2026-12-03 15:12:42 UTC  CROP  P05 P05_c01.jpg scan_box=1301,520,1598,711 size=700x450
2026-12-03 15:12:43 UTC  CROP  P06 P06_c01.jpg scan_box=260,736,517,844 size=700x294
2026-12-03 15:12:44 UTC  CROP  P06 P06_c02.jpg scan_box=260,1110,530,1193 size=700x215
2026-12-03 15:12:45 UTC  CROP  P07 P07_c01.jpg scan_box=267,1452,767,1563 size=700x155
2026-12-03 15:12:46 UTC  CROP  P10 P10_c01.jpg scan_box=287,1926,559,2035 size=700x281
2026-12-03 15:12:46 UTC  CROP  P11 P11_c01.jpg scan_box=930,1899,1351,1990 size=700x151
2026-12-03 15:12:47 UTC  CROP  P11 P11_c02.jpg scan_box=1231,1838,1594,1967 size=700x249
2026-12-03 15:12:48 UTC  CROP  P12 P12_c01.jpg scan_box=297,2155,523,2245 size=700x279
2026-12-03 15:14:18 UTC  READINGS  places=9 letters=18 seen_sha256=9a8dae8f161af4ae710b39ffb8e20df6b88ab022c60755113852dcb7a190b23a
2026-12-03 15:16:38 UTC  CROP  X01 X01_c01.jpg scan_box=515,2021,596,2096 size=700x648 on=G04
2026-12-03 15:18:28 UTC  APPLY  places=9 changed=5 page_sha256=5b5fac15c9e922f1431494d1119f8d590b4ec203df6a59b2b42603440c3d8690 answers_sha256=8e3f568e7be9ca931f209fad5495ed013bb0c3a1c332abf05d905f9afd39504d unknown_commands=0
2026-12-03 15:18:28 UTC  DONE  all conditions hold
```
