# How the run worked: Q157x2_66_157-2_332

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_66_157-2_332

Page: cote 157-2, scan 332. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:49 UTC  PLACES  places=3 pictures=5 his=0 placed_by_map=16
2026-12-03 16:02:14 UTC  CROP  P03 P03_c01.jpg scan_box=1258,183,1337,243 size=700x532
2026-12-03 16:02:14 UTC  CROP  P05 P05_c01.jpg scan_box=621,379,805,459 size=700x304
2026-12-03 16:02:14 UTC  CROP  P10 P10_c01.jpg scan_box=862,942,943,1001 size=700x510
2026-12-03 16:03:44 UTC  CROP  P05 P05_c02.jpg scan_box=925,368,1028,439 size=700x483
2026-12-03 16:04:00 UTC  READINGS  places=3 letters=3 seen_sha256=07a0aa334bc9efb4c27afc375fc17696b482310fe730b3c3cc75973c4b28b29a
2026-12-03 16:05:24 UTC  CROP  P16 P16_c01.jpg scan_box=281,2044,350,2141 size=498x700
2026-12-03 16:07:02 UTC  APPLY  places=3 changed=2 page_sha256=a69c23733cb91dcce5776dc292b856ac623d1a933c23dd4153b13ea669b9f5db answers_sha256=209ef76bd093621640ff7f5a984f45c029824fdf881bda9823b7929abd59774b unknown_commands=0
2026-12-03 16:07:02 UTC  DONE  all conditions hold
2026-12-03 16:07:40 UTC  DONE  all conditions hold
```
