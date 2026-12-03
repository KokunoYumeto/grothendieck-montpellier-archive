# How the run worked: Q157x1_16_157-1_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_16_157-1_077

Page: cote 157-1, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 17:01:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:56:03 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 16:56:51 UTC  CROP  P01 P01_c01.jpg scan_box=413,93,896,177 size=700x122
2026-12-03 16:56:51 UTC  CROP  P04 P04_c01.jpg scan_box=1005,363,1372,458 size=700x181
2026-12-03 16:56:51 UTC  CROP  P10 P10_c01.jpg scan_box=536,1150,814,1242 size=700x232
2026-12-03 16:56:51 UTC  CROP  P13 P13_c01.jpg scan_box=429,1487,535,1594 size=693x700
2026-12-03 16:56:52 UTC  CROP  P15 P15_c01.jpg scan_box=961,1720,1101,1828 size=700x540
2026-12-03 16:56:52 UTC  CROP  P17 P17_c01.jpg scan_box=777,769,1232,935 size=700x255 on=G02
2026-12-03 16:56:52 UTC  CROP  P17 P17_c02.jpg scan_box=1189,746,1654,911 size=700x248 on=G02
2026-12-03 16:56:52 UTC  CROP  P17 P17_c03.jpg scan_box=1430,865,1671,1098 size=700x677 on=G02
2026-12-03 16:57:47 UTC  READINGS  places=7 letters=7 seen_sha256=590f106ccc525e0fb0f5af79fa0514c43eb5652fefe80cd7e551edd43758c439
2026-12-03 16:58:48 UTC  CROP  P12 P12_c01.jpg scan_box=1015,1286,1128,1383 size=700x601
2026-12-03 16:58:48 UTC  CROP  X01 X01_c01.jpg scan_box=1375,1012,1522,1082 size=700x333 on=G02
2026-12-03 16:59:29 UTC  CROP  X02 X02_c01.jpg scan_box=1008,2218,1109,2301 size=700x575 on=G05
2026-12-03 17:01:27 UTC  APPLY  places=7 changed=5 page_sha256=c7b0f8ecbd34ae1f0f8153eb5a999ced3ca2406cd99dde3c963da13b71e5324e answers_sha256=ee1f8a5c1a56ad8531d697f790947bf75f9cdb2dcfe455484b83132c3193610e unknown_commands=0
2026-12-03 17:01:27 UTC  DONE  all conditions hold
```
