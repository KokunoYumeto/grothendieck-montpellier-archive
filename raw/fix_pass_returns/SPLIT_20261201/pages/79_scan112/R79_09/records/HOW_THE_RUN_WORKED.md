# How the run worked: R79_09_79_112

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R79_09_79_112

Page: cote 79, scan 112. Written by tools/done.py from out/progress.log, 2026-12-01 18:07:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:08 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=9
2026-12-01 18:01:04 UTC  CROP  P01 P01_c01.jpg scan_box=779,14,866,75 size=700x491
2026-12-01 18:01:04 UTC  CROP  P05 P05_c01.jpg scan_box=1302,51,1526,255 size=700x638 on=page.jpg
2026-12-01 18:01:05 UTC  CROP  P15 P15_c01.jpg scan_box=585,558,908,719 size=700x349
2026-12-01 18:01:05 UTC  CROP  P15 P15_c02.jpg scan_box=1285,510,1657,664 size=700x290
2026-12-01 18:01:05 UTC  CROP  P16 P16_c01.jpg scan_box=755,850,1122,955 size=700x200
2026-12-01 18:01:05 UTC  CROP  P18 P18_c01.jpg scan_box=586,1198,811,1276 size=700x243
2026-12-01 18:01:06 UTC  CROP  P20 P20_c01.jpg scan_box=861,1235,1235,1368 size=700x249
2026-12-01 18:01:06 UTC  CROP  P24 P24_c01.jpg scan_box=865,1843,1522,1975 size=700x141
2026-12-01 18:01:06 UTC  CROP  P24 P24_c02.jpg scan_box=920,1652,1662,1839 size=700x176
2026-12-01 18:01:07 UTC  CROP  P25 P25_c01.jpg scan_box=422,1972,858,2091 size=700x191
2026-12-01 18:01:07 UTC  CROP  P26 P26_c01.jpg scan_box=576,2039,1087,2178 size=700x190
2026-12-01 18:01:07 UTC  CROP  P27 P27_c01.jpg scan_box=1081,2022,1396,2123 size=700x224
2026-12-01 18:01:07 UTC  CROP  P33 P33_c01.jpg scan_box=18,1846,586,2220 size=700x461
2026-12-01 18:02:02 UTC  READINGS  places=11 letters=22 seen_sha256=c5069efa70bd48f7ab11d798b7a0eb0e52b03f6bb0a98fb65c2457dc7d9407ea
2026-12-01 18:02:54 UTC  APPLY  places=11 changed=0 page_sha256=a45f92f1f101811084ce0429615a10b32da9a398380958c8762937a8ca627597 answers_sha256=35fe6e7a3bb78e26e5715b400ba848e3b0c609a9761217a369bf39283be3e4da unknown_commands=0
2026-12-01 18:02:54 UTC  DONE  all conditions hold
2026-12-01 18:07:36 UTC  DONE  all conditions hold
```
