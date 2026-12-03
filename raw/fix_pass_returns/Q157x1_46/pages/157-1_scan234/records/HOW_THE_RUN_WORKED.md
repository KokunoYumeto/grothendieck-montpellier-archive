# How the run worked: Q157x1_46_157-1_234

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_46_157-1_234

Page: cote 157-1, scan 234. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:41 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=28
2026-12-03 16:07:48 UTC  CROP  P01 P01_c01.jpg scan_box=667,99,772,166 size=700x447
2026-12-03 16:07:48 UTC  CROP  P04 P04_c01.jpg scan_box=1022,286,1213,382 size=700x352
2026-12-03 16:07:49 UTC  CROP  P09 P09_c01.jpg scan_box=1005,479,1321,576 size=700x215
2026-12-03 16:07:49 UTC  CROP  P17 P17_c01.jpg scan_box=888,1705,1020,1799 size=700x498
2026-12-03 16:07:49 UTC  CROP  P21 P21_c01.jpg scan_box=1126,1843,1254,1949 size=700x580
2026-12-03 16:07:49 UTC  CROP  P24 P24_c01.jpg scan_box=1141,2087,1310,2191 size=700x431
2026-12-03 16:07:50 UTC  CROP  P25 P25_c01.jpg scan_box=368,2192,691,2274 size=700x178
2026-12-03 16:07:50 UTC  CROP  P26 P26_c01.jpg scan_box=655,2248,826,2321 size=700x299
2026-12-03 16:07:50 UTC  CROP  P27 P27_c01.jpg scan_box=1357,2185,1477,2273 size=700x513
2026-12-03 16:09:26 UTC  CROP  P20 P20_c01.jpg scan_box=956,1860,1076,1964 size=700x607
2026-12-03 16:10:07 UTC  READINGS  places=9 letters=9 seen_sha256=d6da315a52d988da85ffc153ff2eaf4b72822ba0d8abe4d411231d514383ce1e
2026-12-03 16:12:13 UTC  CROP  P09 P09_c02.jpg scan_box=1139,491,1277,540 size=700x249
2026-12-03 16:12:13 UTC  CROP  P25 P25_c02.jpg scan_box=387,2200,565,2268 size=700x267
2026-12-03 16:13:28 UTC  APPLY  places=9 changed=7 page_sha256=d7e4e1183a021c0830abd68db12a6c792bf7dc3740dd11aa0b7bc3edc871351e answers_sha256=578074a54986e0f385ea981f1fd415c84b6bc503d6bc692e183417e66bfb555b unknown_commands=0
2026-12-03 16:13:28 UTC  DONE  all conditions hold
2026-12-03 16:30:37 UTC  DONE  all conditions hold
```
