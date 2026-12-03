# How the run worked: Q157x4_35_157-4_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_35_157-4_176

Page: cote 157-4, scan 176. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:58 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 15:31:41 UTC  CROP  P01 P01_c01.jpg scan_box=661,186,947,267 size=700x198
2026-12-03 15:31:42 UTC  CROP  P02 P02_c01.jpg scan_box=718,368,799,432 size=700x553
2026-12-03 15:31:42 UTC  CROP  P03 P03_c01.jpg scan_box=1043,367,1173,426 size=700x318
2026-12-03 15:31:42 UTC  CROP  P06 P06_c01.jpg scan_box=965,432,1097,515 size=700x440
2026-12-03 15:31:42 UTC  CROP  P07 P07_c01.jpg scan_box=1299,436,1461,511 size=700x324
2026-12-03 15:31:43 UTC  CROP  P10 P10_c01.jpg scan_box=230,713,553,777 size=700x139
2026-12-03 15:31:43 UTC  CROP  P11 P11_c01.jpg scan_box=433,753,625,836 size=700x303
2026-12-03 15:31:43 UTC  CROP  P11 P11_c02.jpg scan_box=1364,866,1568,959 size=700x319
2026-12-03 15:31:43 UTC  CROP  P16 P16_c01.jpg scan_box=860,1519,990,1597 size=700x420
2026-12-03 15:31:44 UTC  CROP  P20 P20_c01.jpg scan_box=1201,2009,1613,2146 size=700x233
2026-12-03 15:31:44 UTC  CROP  P21 P21_c01.jpg scan_box=599,2252,778,2342 size=700x352
2026-12-03 15:32:46 UTC  READINGS  places=10 letters=10 seen_sha256=aeda043f964bbbfb22c5ea4d50596940c8500145fe53e05e5bb456c310ad3b85
2026-12-03 15:33:27 UTC  CROP  X01 X01_c01.jpg scan_box=1498,1041,1638,1120 size=700x395 on=G02
2026-12-03 15:34:48 UTC  APPLY  places=10 changed=10 page_sha256=c728bbe14f1468683f3c0490b2094789e73de3277290cf781e88a2a3beb2cc11 answers_sha256=d403ea2852512d770843f634b12c9432d15c5c98158d438340c2057f93be8977 unknown_commands=0
2026-12-03 15:34:48 UTC  DONE  all conditions hold
```
