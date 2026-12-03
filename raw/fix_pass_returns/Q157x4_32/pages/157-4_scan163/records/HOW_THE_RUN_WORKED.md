# How the run worked: Q157x4_32_157-4_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_32_157-4_163

Page: cote 157-4, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 19:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:09:41 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 19:10:45 UTC  CROP  P01 P01_c01.jpg scan_box=792,156,898,217 size=700x403
2026-12-03 19:10:45 UTC  CROP  P02 P02_c01.jpg scan_box=206,272,311,391 size=618x700
2026-12-03 19:10:45 UTC  CROP  P03 P03_c01.jpg scan_box=253,384,424,457 size=700x299
2026-12-03 19:10:45 UTC  CROP  P04 P04_c01.jpg scan_box=597,432,806,499 size=700x224
2026-12-03 19:10:46 UTC  CROP  P05 P05_c01.jpg scan_box=1408,629,1660,710 size=700x225
2026-12-03 19:10:46 UTC  CROP  P06 P06_c01.jpg scan_box=961,685,1274,812 size=700x284
2026-12-03 19:10:46 UTC  CROP  P09 P09_c01.jpg scan_box=244,1131,420,1225 size=700x374
2026-12-03 19:10:46 UTC  CROP  P09 P09_c02.jpg scan_box=672,1100,798,1187 size=700x483
2026-12-03 19:10:46 UTC  CROP  P11 P11_c01.jpg scan_box=307,1433,406,1500 size=700x474
2026-12-03 19:10:46 UTC  CROP  P14 P14_c01.jpg scan_box=878,1815,1468,1936 size=700x144
2026-12-03 19:10:46 UTC  CROP  P15 P15_c01.jpg scan_box=1231,1964,1386,2052 size=700x397
2026-12-03 19:10:47 UTC  CROP  P17 P17_c01.jpg scan_box=590,2253,794,2336 size=700x285
2026-12-03 19:12:32 UTC  READINGS  places=11 letters=11 seen_sha256=7f605270370e4a63a8935f6f0750d3f1ecd06fac4bc0d3d1937b867c3cef1a69
2026-12-03 19:13:38 UTC  CROP  P17 P17_c02.jpg scan_box=680,2290,749,2331 size=700x416
2026-12-03 19:13:38 UTC  CROP  X01 X01_c01.jpg scan_box=234,1333,379,1417 size=700x406 on=G03
2026-12-03 19:17:05 UTC  APPLY  places=11 changed=8 page_sha256=07bcb86e6c8bc273c8334bf156a5c6dcbf2daf4313c80a6cf602b0118898f67e answers_sha256=8e840cd1d4f71f5bc4499254c410819acc08796b6a27dc4ce781d3d2171acb5d unknown_commands=0
2026-12-03 19:17:05 UTC  DONE  all conditions hold
2026-12-03 19:18:40 UTC  DONE  all conditions hold
```
