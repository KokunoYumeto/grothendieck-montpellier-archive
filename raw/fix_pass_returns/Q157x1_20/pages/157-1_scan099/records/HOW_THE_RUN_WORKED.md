# How the run worked: Q157x1_20_157-1_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_20_157-1_099

Page: cote 157-1, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:40 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=16
2026-12-03 15:56:20 UTC  CROP  P03 P03_c01.jpg scan_box=318,490,897,600 size=700x133
2026-12-03 15:56:21 UTC  CROP  P08 P08_c01.jpg scan_box=1418,964,1533,1049 size=700x517
2026-12-03 15:56:21 UTC  CROP  P12 P12_c01.jpg scan_box=988,1491,1108,1583 size=700x537
2026-12-03 15:56:21 UTC  CROP  P14 P14_c01.jpg scan_box=772,1922,1055,2027 size=700x260
2026-12-03 15:56:21 UTC  CROP  P16 P16_c01.jpg scan_box=1117,2198,1315,2288 size=700x318
2026-12-03 15:56:54 UTC  READINGS  places=5 letters=5 seen_sha256=864f04c468eceb0aa5b69c0e46e6b66b770ab55466906c541d4b9fa9b250f6fb
2026-12-03 15:57:43 UTC  CROP  P12 P12_c02.jpg scan_box=520,1953,621,2050 size=700x672 on=G02
2026-12-03 15:57:43 UTC  CROP  P14 P14_c02.jpg scan_box=1415,1448,1554,1540 size=700x463 on=G02
2026-12-03 15:58:17 UTC  APPLY  places=5 changed=4 page_sha256=3d10d21a3421270eeb02f05e55012a49956b2ea921ceaa36ff55d02990b57ccf answers_sha256=650f6dbda73d5503eea40adbcb5655d660d83f7f3f7ef1a76e6d2fb6f5a960e8 unknown_commands=0
2026-12-03 15:58:18 UTC  DONE  all conditions hold
```
