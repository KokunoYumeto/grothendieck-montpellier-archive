# How the run worked: Q158_12_158_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_12_158_072

Page: cote 158, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:47 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=5
2026-12-02 09:21:09 UTC  CROP  P01 P01_c01.jpg scan_box=90,8,547,292 size=700x435
2026-12-02 09:21:09 UTC  CROP  P01 P01_c02.jpg scan_box=86,299,620,548 size=700x326
2026-12-02 09:21:10 UTC  CROP  P02 P02_c01.jpg scan_box=1301,502,1649,699 size=700x396
2026-12-02 09:21:10 UTC  CROP  P02 P02_c02.jpg scan_box=1031,889,1286,976 size=700x239 on=G02
2026-12-02 09:21:10 UTC  CROP  P03 P03_c01.jpg scan_box=83,989,442,1322 size=700x649 on=G03
2026-12-02 09:21:10 UTC  CROP  P04 P04_c01.jpg scan_box=595,1052,1270,1294 size=700x251
2026-12-02 09:21:10 UTC  CROP  P04 P04_c02.jpg scan_box=758,1359,1068,1682 size=672x700
2026-12-02 09:21:11 UTC  CROP  P04 P04_c03.jpg scan_box=1147,1481,1616,1784 size=700x452
2026-12-02 09:21:11 UTC  CROP  P05 P05_c01.jpg scan_box=411,1741,592,1845 size=700x402
2026-12-02 09:22:33 UTC  READINGS  places=5 letters=10 seen_sha256=ab930abe84b2a7476be04adbfdce4a48f8f800b2fa98d535e562950576019bf0
2026-12-02 09:23:32 UTC  CROP  P04 P04_c04.jpg scan_box=212,1447,526,1751 size=700x678
2026-12-02 09:23:32 UTC  CROP  X01 X01_c01.jpg scan_box=640,1704,997,1913 size=700x410 on=G03
2026-12-02 09:24:58 UTC  APPLY  places=5 changed=2 page_sha256=4019e833cd925628f1711a1bfc9e2782fe185fd31d87da0b9d9c0bc20c68adcf answers_sha256=366f2bc2c2c0fac4aa13e1b398372e776b349d7a6144b24f7ea1ae2931bd415e unknown_commands=0
2026-12-02 09:24:58 UTC  DONE  all conditions hold
2026-12-02 09:35:46 UTC  DONE  all conditions hold
```
