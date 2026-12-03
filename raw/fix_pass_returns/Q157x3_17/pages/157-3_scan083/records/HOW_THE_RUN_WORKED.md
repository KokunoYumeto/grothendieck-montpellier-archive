# How the run worked: Q157x3_17_157-3_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_17_157-3_083

Page: cote 157-3, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:28 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 18:16:08 UTC  CROP  P01 P01_c01.jpg scan_box=488,317,566,393 size=700x682
2026-12-03 18:16:09 UTC  CROP  P01 P01_c02.jpg scan_box=485,132,564,239 size=517x700
2026-12-03 18:16:09 UTC  CROP  P02 P02_c01.jpg scan_box=1514,172,1679,252 size=700x339
2026-12-03 18:16:10 UTC  CROP  P03 P03_c01.jpg scan_box=624,474,740,532 size=700x350
2026-12-03 18:16:10 UTC  CROP  P05 P05_c01.jpg scan_box=254,672,424,762 size=700x371
2026-12-03 18:16:11 UTC  CROP  P07 P07_c01.jpg scan_box=1117,802,1225,876 size=700x480
2026-12-03 18:16:11 UTC  CROP  P09 P09_c01.jpg scan_box=1339,961,1600,1072 size=700x298
2026-12-03 18:16:12 UTC  CROP  P10 P10_c01.jpg scan_box=1147,1202,1348,1283 size=700x282
2026-12-03 18:16:12 UTC  CROP  P11 P11_c01.jpg scan_box=1357,1180,1499,1261 size=700x399
2026-12-03 18:16:54 UTC  READINGS  places=8 letters=8 seen_sha256=fd3422c8d2ef27d87f0b2b0ee42627a25da26792fc2b611c112724bfd8a07f8f
2026-12-03 18:18:02 UTC  CROP  P01 P01_c03.jpg scan_box=238,256,326,321 size=700x517
2026-12-03 18:18:03 UTC  CROP  P01 P01_c04.jpg scan_box=740,128,840,396 size=261x700
2026-12-03 18:18:03 UTC  CROP  P04 P04_c01.jpg scan_box=1399,433,1524,524 size=700x510
2026-12-03 18:18:54 UTC  APPLY  places=8 changed=8 page_sha256=e7723ba81f0e502c06fbe78e7b3f2dc6447dc4818318aac37a5ee94360014c38 answers_sha256=242c5be929ac66fcc139ca9e786294895e8bb103deeb26ad585d2d65c46b75c7 unknown_commands=0
2026-12-03 18:18:54 UTC  DONE  all conditions hold
2026-12-03 18:36:43 UTC  APPLY-STOPPED  row P07: confidence is ''; write high, medium or low.
2026-12-03 18:36:51 UTC  APPLY  places=8 changed=9 page_sha256=abfdb7acb638a30d8c2e33de2e1d78ace25d5d37ccd9430173e3179b9db7962b answers_sha256=b86f0162a1154c390f6ab9591c01f7e8b94e8a5b335e624758b3b88e25a5fd07 unknown_commands=0
2026-12-03 18:36:51 UTC  DONE  all conditions hold
2026-12-03 18:40:49 UTC  DONE  all conditions hold
```
