# How the run worked: N34_13_34_148

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_13_34_148

Page: cote 34, scan 148. Written by tools/done.py from out/progress.log, 2026-12-01 18:03:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:41:35 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=11
2026-12-01 17:42:15 UTC  CROP  P02 P02_c01.jpg scan_box=1331,74,1525,151 size=700x278
2026-12-01 17:42:16 UTC  CROP  P05 P05_c01.jpg scan_box=559,210,663,291 size=700x545
2026-12-01 17:42:18 UTC  CROP  P07 P07_c01.jpg scan_box=526,428,801,504 size=700x193
2026-12-01 17:42:19 UTC  CROP  P09 P09_c01.jpg scan_box=261,520,772,636 size=700x159
2026-12-01 17:42:20 UTC  CROP  P10 P10_c01.jpg scan_box=820,657,1038,754 size=700x311
2026-12-01 17:42:21 UTC  CROP  P11 P11_c01.jpg scan_box=1355,678,1427,741 size=700x612
2026-12-01 17:42:21 UTC  CROP  P12 P12_c01.jpg scan_box=1050,850,1407,948 size=700x192
2026-12-01 17:42:22 UTC  CROP  P14 P14_c01.jpg scan_box=947,1029,1421,1163 size=700x198
2026-12-01 17:42:23 UTC  CROP  P14 P14_c02.jpg scan_box=678,1215,1090,1335 size=700x204
2026-12-01 17:42:23 UTC  CROP  P16 P16_c01.jpg scan_box=1302,1359,1472,1466 size=700x441
2026-12-01 17:42:23 UTC  CROP  P18 P18_c01.jpg scan_box=954,1495,1250,1592 size=700x229
2026-12-01 17:42:23 UTC  CROP  P18 P18_c02.jpg scan_box=727,1641,1076,1744 size=700x207
2026-12-01 17:42:51 UTC  CROP  P07 P07_c02.jpg scan_box=641,437,756,502 size=700x396
2026-12-01 17:42:52 UTC  CROP  P16 P16_c02.jpg scan_box=1191,1356,1381,1446 size=700x332
2026-12-01 17:43:28 UTC  READINGS  places=10 letters=18 seen_sha256=1d27a8a74f93d184b3b874d1f46a5cca6980dd8e7ff68472dcf43fad7b7e7c00
2026-12-01 17:43:40 UTC  CROP  P12 P12_c02.jpg scan_box=612,867,733,946 size=700x457
2026-12-01 17:45:04 UTC  APPLY-STOPPED  row P02: confidence is ''; write high, medium or low.
2026-12-01 17:45:17 UTC  APPLY  places=10 changed=6 page_sha256=10527229ad6ee683f73557526691d8b47b565784a6ef291c14e802aa40b89f2a answers_sha256=383708c9d19fb98499e62060b3665ec76e24f0af03c83f23eee8fc66a7cf946c unknown_commands=0
2026-12-01 17:45:17 UTC  DONE  all conditions hold
2026-12-01 18:03:59 UTC  DONE  all conditions hold
```
