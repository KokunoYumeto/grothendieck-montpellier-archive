# How the run worked: Q157x1_44_157-1_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_44_157-1_224

Page: cote 157-1, scan 224. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:12 UTC.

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
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:59 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=11
2026-12-03 16:05:05 UTC  CROP  P01 P01_c01.jpg scan_box=1149,166,1281,242 size=700x403
2026-12-03 16:05:05 UTC  CROP  P03 P03_c01.jpg scan_box=1271,546,1506,654 size=700x322
2026-12-03 16:05:05 UTC  CROP  P04 P04_c01.jpg scan_box=594,999,839,1079 size=700x229
2026-12-03 16:05:06 UTC  CROP  P04 P04_c02.jpg scan_box=852,985,1015,1090 size=700x451
2026-12-03 16:05:06 UTC  CROP  P05 P05_c01.jpg scan_box=591,1195,733,1299 size=700x513
2026-12-03 16:05:06 UTC  CROP  P07 P07_c01.jpg scan_box=678,1535,808,1607 size=700x388 on=G05
2026-12-03 16:05:06 UTC  CROP  P08 P08_c01.jpg scan_box=681,1849,863,1939 size=700x346
2026-12-03 16:05:07 UTC  CROP  P09 P09_c01.jpg scan_box=1358,1780,1620,1842 size=700x166
2026-12-03 16:05:07 UTC  CROP  P10 P10_c01.jpg scan_box=412,1945,802,2035 size=700x162
2026-12-03 16:05:07 UTC  CROP  P11 P11_c01.jpg scan_box=982,1903,1149,2004 size=700x423
2026-12-03 16:06:53 UTC  READINGS  places=8 letters=8 seen_sha256=55352e40d8c19e439b771deccf9245b95e20190f7907c52cb176b3cfc5427fc8
2026-12-03 16:09:43 UTC  APPLY  places=8 changed=8 page_sha256=781c43ca184e1adc62e90c4cf31137356d0bff9490f34abf7ed4b66f3780fdde answers_sha256=0cfed20c5a4957aceb0d78423a2c1696e072e7ac9d89694a01fb9cbea9659bbb unknown_commands=0
2026-12-03 16:09:43 UTC  DONE  all conditions hold
2026-12-03 16:27:12 UTC  DONE  all conditions hold
```
