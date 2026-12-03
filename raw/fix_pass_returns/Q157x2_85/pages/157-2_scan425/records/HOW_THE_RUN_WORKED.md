# How the run worked: Q157x2_85_157-2_425

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_85_157-2_425

Page: cote 157-2, scan 425. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:38 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=21
2026-12-03 18:21:32 UTC  CROP  P01 P01_c01.jpg scan_box=707,190,843,283 size=700x479
2026-12-03 18:21:32 UTC  CROP  P01 P01_c02.jpg scan_box=840,192,1042,279 size=700x301
2026-12-03 18:21:32 UTC  CROP  P02 P02_c01.jpg scan_box=1358,277,1434,363 size=619x700
2026-12-03 18:21:32 UTC  CROP  P05 P05_c01.jpg scan_box=208,683,594,776 size=700x169
2026-12-03 18:21:32 UTC  CROP  P11 P11_c01.jpg scan_box=434,1079,789,1171 size=700x181
2026-12-03 18:21:33 UTC  CROP  P11 P11_c02.jpg scan_box=962,1054,1259,1142 size=700x207
2026-12-03 18:21:33 UTC  CROP  P11 P11_c03.jpg scan_box=1258,1041,1560,1147 size=700x246
2026-12-03 18:21:33 UTC  CROP  P14 P14_c01.jpg scan_box=1432,1384,1619,1485 size=700x378
2026-12-03 18:21:33 UTC  CROP  P16 P16_c01.jpg scan_box=1422,1661,1501,1715 size=700x478
2026-12-03 18:21:33 UTC  CROP  P19 P19_c01.jpg scan_box=711,1952,983,2059 size=700x275
2026-12-03 18:21:33 UTC  CROP  P19 P19_c02.jpg scan_box=698,2051,962,2221 size=700x451
2026-12-03 18:22:15 UTC  READINGS  places=7 letters=7 seen_sha256=2b34423417263787559f65762af273fb3eb53a16f1eeaef1c681bb2276a42d12
2026-12-03 18:23:31 UTC  CROP  P05 P05_c02.jpg scan_box=415,713,589,765 size=700x209
2026-12-03 18:24:46 UTC  APPLY  places=7 changed=7 page_sha256=3bb2b695ecde0de273d125538e2823e9ee7a81329cc91842624014b80ba2a5ec answers_sha256=649e79ebd16de06a603d1e3c0128eb40c9e1ca276284841919cf4d67c1547c9b unknown_commands=0
2026-12-03 18:24:46 UTC  DONE  all conditions hold
```
