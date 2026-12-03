# How the run worked: Q156x8_16_156-8_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_16_156-8_084

Page: cote 156-8, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:07 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=16
2026-12-03 15:41:21 UTC  CROP  P01 P01_c01.jpg scan_box=612,92,1112,205 size=700x158
2026-12-03 15:41:22 UTC  CROP  P03 P03_c01.jpg scan_box=392,773,477,878 size=567x700
2026-12-03 15:41:23 UTC  CROP  P03 P03_c02.jpg scan_box=400,904,481,1012 size=525x700
2026-12-03 15:41:23 UTC  CROP  P05 P05_c01.jpg scan_box=1170,1019,1329,1109 size=700x396
2026-12-03 15:41:24 UTC  CROP  P06 P06_c01.jpg scan_box=503,1182,711,1260 size=700x262
2026-12-03 15:41:25 UTC  CROP  P07 P07_c01.jpg scan_box=292,1434,557,1519 size=700x225
2026-12-03 15:41:25 UTC  CROP  P09 P09_c01.jpg scan_box=549,1711,693,1801 size=700x437
2026-12-03 15:41:26 UTC  CROP  P10 P10_c01.jpg scan_box=767,1669,938,1779 size=700x450
2026-12-03 15:41:26 UTC  CROP  P13 P13_c01.jpg scan_box=517,1988,797,2069 size=700x202
2026-12-03 15:41:27 UTC  CROP  P15 P15_c01.jpg scan_box=312,2133,641,2202 size=700x147
2026-12-03 15:41:28 UTC  CROP  P16 P16_c01.jpg scan_box=634,2175,736,2269 size=700x645
2026-12-03 15:41:28 UTC  CROP  P16 P16_c02.jpg scan_box=673,2266,773,2335 size=700x483
2026-12-03 15:41:29 UTC  CROP  P16 P16_c03.jpg scan_box=1201,2241,1332,2312 size=700x379
2026-12-03 15:41:30 UTC  CROP  P16 P16_c04.jpg scan_box=1234,2301,1392,2345 size=700x195
2026-12-03 15:41:30 UTC  CROP  P16 P16_c05.jpg scan_box=1401,2246,1641,2345 size=700x289
2026-12-03 15:42:17 UTC  READINGS  places=10 letters=19 seen_sha256=941944cd728cdae1489c6f208affa8dcc910f4c2c2bd353c4519c6bfe6fef3ef
2026-12-03 15:47:05 UTC  APPLY  places=10 changed=6 page_sha256=74167ac3a347c8dcf80c36c30b2faa6920dcd0447f684dba35f60dc033659d0a answers_sha256=b56c8db2c6ec621bc6b7b8e420035e8d0c5e67d84fd98358781eeec3bc03d80f unknown_commands=0
2026-12-03 15:47:06 UTC  DONE  all conditions hold
2026-12-03 15:47:50 UTC  DONE  all conditions hold
```
