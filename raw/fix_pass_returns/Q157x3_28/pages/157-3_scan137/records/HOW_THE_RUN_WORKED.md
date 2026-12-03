# How the run worked: Q157x3_28_157-3_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_28_157-3_137

Page: cote 157-3, scan 137. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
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
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:28 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=27
2026-12-03 20:39:42 UTC  CROP  P09 P09_c01.jpg scan_box=706,887,1034,977 size=700x192
2026-12-03 20:39:42 UTC  CROP  P11 P11_c01.jpg scan_box=799,1287,1118,1398 size=700x244
2026-12-03 20:39:42 UTC  CROP  P15 P15_c01.jpg scan_box=1232,1471,1406,1556 size=700x342
2026-12-03 20:39:42 UTC  CROP  P18 P18_c01.jpg scan_box=210,1874,382,1967 size=700x378
2026-12-03 20:39:42 UTC  CROP  P19 P19_c01.jpg scan_box=590,1911,879,2018 size=700x259
2026-12-03 20:39:42 UTC  CROP  P21 P21_c01.jpg scan_box=646,1980,1009,2096 size=700x224
2026-12-03 20:39:42 UTC  CROP  P25 P25_c01.jpg scan_box=523,2158,794,2247 size=700x230
2026-12-03 20:39:42 UTC  CROP  P26 P26_c01.jpg scan_box=950,2097,1409,2214 size=700x178
2026-12-03 20:39:53 UTC  CROP  P21 P21_c02.jpg scan_box=637,2009,745,2102 size=700x603
2026-12-03 20:39:53 UTC  CROP  P26 P26_c02.jpg scan_box=911,2122,1072,2223 size=700x439
2026-12-03 20:40:02 UTC  READINGS  places=8 letters=8 seen_sha256=7d34337ad192570be766cd3bcaa908a637de744f12678b26d6df4fabbbe343b0
2026-12-03 20:40:38 UTC  APPLY  places=8 changed=7 page_sha256=5bc2c8c93e24a0f1fe268a3f5d8bb9c8b9c9ccfa8a93491b24112782b4473c15 answers_sha256=85d9b5f1bdcc7a3d9eee19003cc2558d499478df5213c7c09100b4204a0dfebb unknown_commands=0
2026-12-03 20:40:38 UTC  DONE  all conditions hold
2026-12-03 20:44:38 UTC  DONE  all conditions hold
```
