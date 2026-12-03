# How the run worked: Q157x1_39_157-1_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_39_157-1_199

Page: cote 157-1, scan 199. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:51:18 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:52:17 UTC  CROP  P01 P01_c01.jpg scan_box=583,187,875,265 size=700x187
2026-12-03 15:52:17 UTC  CROP  P02 P02_c01.jpg scan_box=191,408,291,507 size=700x693
2026-12-03 15:52:17 UTC  CROP  P02 P02_c02.jpg scan_box=728,358,1068,497 size=700x286
2026-12-03 15:52:17 UTC  CROP  P04 P04_c01.jpg scan_box=607,816,877,1022 size=700x534
2026-12-03 15:52:18 UTC  CROP  P04 P04_c02.jpg scan_box=960,796,1353,937 size=700x251
2026-12-03 15:52:18 UTC  CROP  P06 P06_c01.jpg scan_box=215,1233,359,1344 size=700x540
2026-12-03 15:52:18 UTC  CROP  P06 P06_c02.jpg scan_box=507,1215,852,1355 size=700x284
2026-12-03 15:52:18 UTC  CROP  P07 P07_c01.jpg scan_box=1263,1385,1527,1489 size=700x276
2026-12-03 15:52:18 UTC  CROP  P10 P10_c01.jpg scan_box=252,1694,395,1801 size=700x524
2026-12-03 15:52:19 UTC  CROP  P12 P12_c01.jpg scan_box=1296,1886,1584,1979 size=700x226 on=G04
2026-12-03 15:52:19 UTC  CROP  P13 P13_c01.jpg scan_box=1146,1986,1287,2077 size=700x452 on=G04
2026-12-03 15:52:19 UTC  CROP  P15 P15_c01.jpg scan_box=537,2113,662,2174 size=700x342
2026-12-03 15:53:25 UTC  READINGS  places=9 letters=9 seen_sha256=ed3d4a18a1b32d1d752f0f85b22c2a2e31e8d6eac626df797193c422f6e0260e
2026-12-03 15:54:39 UTC  CROP  P12 P12_c02.jpg scan_box=1312,1295,1654,1397 size=700x209 on=G03
2026-12-03 15:55:56 UTC  APPLY  places=9 changed=7 page_sha256=aa56ae506fdd4082b0a52f0b16a0abe7935802d08ff8114ff3bb3d4ca95b9792 answers_sha256=b0d52b3d85d22289639283ce5b9e9d1e90d80745aa71b6f9d99376f8d23c8668 unknown_commands=0
2026-12-03 15:55:56 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:56:06 UTC  CROP  X01 X01_c01.jpg scan_box=617,2052,727,2119 size=700x426 on=G04
2026-12-03 15:56:21 UTC  APPLY  places=9 changed=7 page_sha256=aa56ae506fdd4082b0a52f0b16a0abe7935802d08ff8114ff3bb3d4ca95b9792 answers_sha256=b0d52b3d85d22289639283ce5b9e9d1e90d80745aa71b6f9d99376f8d23c8668 unknown_commands=0
2026-12-03 15:56:21 UTC  DONE  all conditions hold
2026-12-03 16:05:06 UTC  DONE  all conditions hold
```
