# How the run worked: Q137_07_137_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_07_137_027

Page: cote 137, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:29 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-03 15:18:02 UTC  CROP  P01 P01_c01.jpg scan_box=667,83,873,175 size=700x313
2026-12-03 15:18:02 UTC  CROP  P01 P01_c02.jpg scan_box=1148,82,1360,163 size=700x267
2026-12-03 15:18:02 UTC  CROP  P02 P02_c01.jpg scan_box=1116,160,1371,272 size=700x307
2026-12-03 15:18:03 UTC  CROP  P03 P03_c01.jpg scan_box=877,272,1332,366 size=700x145
2026-12-03 15:18:03 UTC  CROP  P04 P04_c01.jpg scan_box=639,383,891,471 size=700x244
2026-12-03 15:18:03 UTC  CROP  P05 P05_c01.jpg scan_box=686,513,1017,597 size=700x178 on=G01
2026-12-03 15:18:03 UTC  CROP  P06 P06_c01.jpg scan_box=1031,511,1484,597 size=700x133 on=G01
2026-12-03 15:18:04 UTC  CROP  P08 P08_c01.jpg scan_box=66,643,717,843 size=700x215 on=page.jpg
2026-12-03 15:18:04 UTC  CROP  P09 P09_c01.jpg scan_box=276,868,455,947 size=700x309
2026-12-03 15:18:04 UTC  CROP  P10 P10_c01.jpg scan_box=890,856,1054,930 size=700x316
2026-12-03 15:18:05 UTC  CROP  P11 P11_c01.jpg scan_box=967,951,1201,1029 size=700x233
2026-12-03 15:18:05 UTC  CROP  P12 P12_c01.jpg scan_box=1068,1023,1185,1101 size=700x467
2026-12-03 15:18:05 UTC  CROP  P14 P14_c01.jpg scan_box=503,1243,1150,1328 size=700x92
2026-12-03 15:18:05 UTC  CROP  P15 P15_c01.jpg scan_box=308,1387,604,1473 size=700x203
2026-12-03 15:18:05 UTC  CROP  P16 P16_c01.jpg scan_box=866,1392,1230,1572 size=700x346
2026-12-03 15:18:06 UTC  CROP  P16 P16_c02.jpg scan_box=1046,1604,1448,1692 size=700x153
2026-12-03 15:18:06 UTC  CROP  P17 P17_c01.jpg scan_box=559,1966,843,2079 size=700x279
2026-12-03 15:18:06 UTC  CROP  P18 P18_c01.jpg scan_box=18,2129,148,2226 size=700x522
2026-12-03 15:19:21 UTC  CROP  P02 P02_c02.jpg scan_box=642,234,779,302 size=700x347
2026-12-03 15:19:22 UTC  CROP  P04 P04_c02.jpg scan_box=763,397,872,454 size=700x366
2026-12-03 15:19:22 UTC  CROP  P17 P17_c02.jpg scan_box=728,1984,998,2068 size=700x218
2026-12-03 15:20:03 UTC  READINGS  places=16 letters=32 seen_sha256=53f9608eddb32649e95239b9219f5da261e9ce83d6e35ff27fe7839c41539b40
2026-12-03 15:21:35 UTC  CROP  P01 P01_c03.jpg scan_box=506,83,632,168 size=700x472
2026-12-03 15:23:48 UTC  APPLY  places=16 changed=5 page_sha256=74df37cf0980645c3f19e770f5be6189057fef0d2d1853151ad81b234827df51 answers_sha256=1c91a5ca3379527ace26bffca9e83f80d375f22990b1bced7e7c4b008251bf20 unknown_commands=0
2026-12-03 15:23:48 UTC  DONE  all conditions hold
```
