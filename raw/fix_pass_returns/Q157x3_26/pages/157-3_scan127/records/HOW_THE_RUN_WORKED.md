# How the run worked: Q157x3_26_157-3_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_26_157-3_127

Page: cote 157-3, scan 127. Written by tools/done.py from out/progress.log, 2026-12-03 18:16:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:36 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=21
2026-12-03 18:12:21 UTC  CROP  P01 P01_c01.jpg scan_box=536,92,631,178 size=700x634
2026-12-03 18:12:21 UTC  CROP  P01 P01_c02.jpg scan_box=749,72,844,163 size=700x671
2026-12-03 18:12:21 UTC  CROP  P06 P06_c01.jpg scan_box=1335,562,1626,637 size=700x180
2026-12-03 18:12:21 UTC  CROP  P10 P10_c01.jpg scan_box=313,877,384,955 size=637x700
2026-12-03 18:12:22 UTC  CROP  P11 P11_c01.jpg scan_box=638,931,906,1025 size=700x246
2026-12-03 18:12:22 UTC  CROP  P12 P12_c01.jpg scan_box=245,1050,346,1125 size=700x520
2026-12-03 18:12:22 UTC  CROP  P15 P15_c01.jpg scan_box=259,1125,424,1195 size=700x297
2026-12-03 18:12:22 UTC  CROP  P18 P18_c01.jpg scan_box=252,1591,368,1655 size=700x386
2026-12-03 18:12:22 UTC  CROP  P19 P19_c01.jpg scan_box=297,1653,376,1711 size=700x514
2026-12-03 18:13:22 UTC  READINGS  places=8 letters=8 seen_sha256=3a57d2403130f2abb000395365b6e868c8936b3ad9b2b07c2f0c9dda36429032
2026-12-03 18:14:06 UTC  CROP  P01 P01_c03.jpg scan_box=258,179,341,238 size=700x498
2026-12-03 18:14:07 UTC  CROP  P06 P06_c02.jpg scan_box=1255,570,1403,631 size=700x289
2026-12-03 18:16:16 UTC  APPLY  places=8 changed=7 page_sha256=3394da298c7170fdd33200428c8fe8dcdca5a18b54f0acff6958883044cfe9f7 answers_sha256=4af5531c4edeb506abc2d8a70f6abd87bd7031e41d6c23163f5cf09b78001701 unknown_commands=0
2026-12-03 18:16:16 UTC  DONE  all conditions hold
```
