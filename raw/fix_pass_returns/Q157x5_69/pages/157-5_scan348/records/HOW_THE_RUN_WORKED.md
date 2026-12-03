# How the run worked: Q157x5_69_157-5_348

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_69_157-5_348

Page: cote 157-5, scan 348. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:33 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=24
2026-12-03 15:53:06 UTC  CROP  P01 P01_c01.jpg scan_box=208,117,357,220 size=700x484
2026-12-03 15:53:07 UTC  CROP  P04 P04_c01.jpg scan_box=699,361,868,461 size=700x414
2026-12-03 15:53:07 UTC  CROP  P05 P05_c01.jpg scan_box=1324,328,1661,420 size=700x191
2026-12-03 15:53:07 UTC  CROP  P07 P07_c01.jpg scan_box=1047,670,1116,765 size=508x700
2026-12-03 15:53:07 UTC  CROP  P10 P10_c01.jpg scan_box=1419,853,1562,952 size=700x485
2026-12-03 15:53:08 UTC  CROP  P17 P17_c01.jpg scan_box=858,1754,1085,1884 size=700x401
2026-12-03 15:53:08 UTC  CROP  P19 P19_c01.jpg scan_box=234,2046,608,2178 size=700x247
2026-12-03 15:53:08 UTC  CROP  P21 P21_c01.jpg scan_box=1501,1904,1664,2007 size=700x442
2026-12-03 15:53:08 UTC  CROP  P23 P23_c01.jpg scan_box=765,2177,948,2280 size=700x394
2026-12-03 15:54:11 UTC  READINGS  places=9 letters=9 seen_sha256=28bd7c0d05d321ddb97cba131df080c554be36085668b228356a08511511d9c1
2026-12-03 15:56:27 UTC  APPLY  places=9 changed=8 page_sha256=d0f89358f0bf5d7655b98ec674d32d0b46363c848f5843e1a9ab7e4de954f05e answers_sha256=a0e2286f65f8632f9adf8b10e8c32fb5c3dad52e6e6dcef15fd5f0c401983339 unknown_commands=0
2026-12-03 15:56:27 UTC  DONE  all conditions hold
2026-12-03 16:04:16 UTC  DONE  all conditions hold
```
