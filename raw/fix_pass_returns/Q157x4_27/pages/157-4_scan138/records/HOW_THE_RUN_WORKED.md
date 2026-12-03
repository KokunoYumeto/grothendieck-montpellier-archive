# How the run worked: Q157x4_27_157-4_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_27_157-4_138

Page: cote 157-4, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:50 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=25
2026-12-03 20:15:58 UTC  CROP  P02 P02_c01.jpg scan_box=508,332,1323,528 size=700x168
2026-12-03 20:15:58 UTC  CROP  P02 P02_c02.jpg scan_box=998,303,1649,553 size=700x269
2026-12-03 20:15:58 UTC  CROP  P05 P05_c01.jpg scan_box=968,930,1205,1042 size=700x331
2026-12-03 20:15:58 UTC  CROP  P09 P09_c01.jpg scan_box=1311,985,1586,1086 size=700x257
2026-12-03 20:15:58 UTC  CROP  P12 P12_c01.jpg scan_box=225,1251,413,1383 size=700x491
2026-12-03 20:15:58 UTC  CROP  P13 P13_c01.jpg scan_box=850,1188,1004,1308 size=700x545
2026-12-03 20:15:58 UTC  CROP  P15 P15_c01.jpg scan_box=923,1307,1187,1421 size=700x302
2026-12-03 20:15:58 UTC  CROP  P16 P16_c01.jpg scan_box=1071,1372,1268,1462 size=700x320
2026-12-03 20:16:07 UTC  CROP  P17 P17_c01.jpg scan_box=1378,1328,1573,1449 size=700x434
2026-12-03 20:16:07 UTC  CROP  P22 P22_c01.jpg scan_box=605,1863,1157,2002 size=700x176
2026-12-03 20:16:07 UTC  CROP  P25 P25_c01.jpg scan_box=741,2156,998,2294 size=700x376
2026-12-03 20:16:08 UTC  CROP  P25 P25_c02.jpg scan_box=1046,2162,1482,2288 size=700x202
2026-12-03 20:16:08 UTC  CROP  P26 P26_c01.jpg scan_box=936,203,1654,415 size=700x207
2026-12-03 20:16:21 UTC  READINGS  places=10 letters=10 seen_sha256=20021839b82b87ba10ffa4f77022ec24b74f899d49d51811e8016b8d16b8d725
2026-12-03 20:16:30 UTC  CROP  X01 X01_c01.jpg scan_box=919,1323,1176,1420 size=700x264 on=G02
2026-12-03 20:17:26 UTC  APPLY-STOPPED  rows P02 and P26 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:17:43 UTC  APPLY  places=10 changed=8 page_sha256=b92d56063780a82cf606c60dee0c54c13f8253d0327ea179894f77b23a89e73d answers_sha256=56ffafa1da0eae45f82b6c085c9a6bfae88ba06e3241beae9142925192a1e2f1 unknown_commands=0
2026-12-03 20:17:43 UTC  DONE  all conditions hold
2026-12-03 20:17:58 UTC  DONE  all conditions hold
```
