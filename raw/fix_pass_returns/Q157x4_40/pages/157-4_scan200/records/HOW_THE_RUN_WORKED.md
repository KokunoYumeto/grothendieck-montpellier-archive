# How the run worked: Q157x4_40_157-4_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_40_157-4_200

Page: cote 157-4, scan 200. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:49 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=25
2026-12-03 15:41:56 UTC  CROP  P01 P01_c01.jpg scan_box=309,179,388,256 size=700x682
2026-12-03 15:41:56 UTC  CROP  P03 P03_c01.jpg scan_box=1034,214,1635,302 size=700x102
2026-12-03 15:41:57 UTC  CROP  P04 P04_c01.jpg scan_box=523,509,660,594 size=700x434
2026-12-03 15:41:57 UTC  CROP  P06 P06_c01.jpg scan_box=457,680,583,764 size=700x467
2026-12-03 15:41:57 UTC  CROP  P12 P12_c01.jpg scan_box=296,1053,461,1152 size=700x420
2026-12-03 15:41:57 UTC  CROP  P15 P15_c01.jpg scan_box=446,1276,587,1349 size=700x362
2026-12-03 15:41:58 UTC  CROP  P16 P16_c01.jpg scan_box=959,1185,1327,1283 size=700x186
2026-12-03 15:41:58 UTC  CROP  P17 P17_c01.jpg scan_box=1469,1169,1667,1252 size=700x293
2026-12-03 15:41:59 UTC  CROP  P18 P18_c01.jpg scan_box=612,1326,855,1412 size=700x248
2026-12-03 15:42:00 UTC  CROP  P23 P23_c01.jpg scan_box=719,1974,872,2045 size=700x325
2026-12-03 15:42:01 UTC  CROP  P24 P24_c01.jpg scan_box=813,2251,1125,2339 size=700x197
2026-12-03 15:43:29 UTC  READINGS  places=11 letters=11 seen_sha256=65813c4032cfb9e1d9ef2a234ad89c5c6c3f4a840ea07eaa18c8cba7079a8ece
2026-12-03 15:44:52 UTC  CROP  X01 X01_c01.jpg scan_box=317,2260,412,2307 size=700x346 on=G06
2026-12-03 15:44:52 UTC  CROP  X02 X02_c01.jpg scan_box=679,2251,857,2329 size=700x307 on=G06
2026-12-03 15:46:30 UTC  APPLY  places=11 changed=11 page_sha256=1fcf9d3f1d2441834021dd51a81e96d7dcec4a235ba83e815aaf005d142e45f5 answers_sha256=ceaa1e62ad53f771148b5aaaa34f4473bd61426e3c5bb5545f6be518ae2cfff7 unknown_commands=0
2026-12-03 15:46:31 UTC  DONE  all conditions hold
```
