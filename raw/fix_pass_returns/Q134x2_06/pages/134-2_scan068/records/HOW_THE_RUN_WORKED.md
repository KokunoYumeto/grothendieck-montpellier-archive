# How the run worked: Q134x2_06_134-2_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_06_134-2_068

Page: cote 134-2, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:45:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:26:38 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=30
2026-12-02 13:27:43 UTC  CROP  P01 P01_c01.jpg scan_box=150,190,301,282 size=700x426
2026-12-02 13:27:43 UTC  CROP  P04 P04_c01.jpg scan_box=348,395,449,484 size=700x617
2026-12-02 13:27:43 UTC  CROP  P11 P11_c01.jpg scan_box=788,933,892,992 size=700x397
2026-12-02 13:27:43 UTC  CROP  P14 P14_c01.jpg scan_box=1461,1266,1600,1321 size=700x277
2026-12-02 13:27:43 UTC  CROP  P15 P15_c01.jpg scan_box=297,1314,517,1394 size=700x255
2026-12-02 13:27:43 UTC  CROP  P17 P17_c01.jpg scan_box=758,1298,936,1397 size=700x389
2026-12-02 13:27:44 UTC  CROP  P27 P27_c01.jpg scan_box=1094,1761,1320,1854 size=700x288
2026-12-02 13:27:44 UTC  CROP  P29 P29_c01.jpg scan_box=298,1866,440,1933 size=700x330
2026-12-02 13:27:44 UTC  CROP  P31 P31_c01.jpg scan_box=85,162,456,496 size=700x630 on=page.jpg
2026-12-02 13:27:44 UTC  CROP  P34 P34_c01.jpg scan_box=12,2030,504,2291 size=700x371 on=page.jpg
2026-12-02 13:27:44 UTC  CROP  P36 P36_c01.jpg scan_box=20,2079,443,2336 size=700x425 on=page.jpg
2026-12-02 13:29:23 UTC  READINGS  places=11 letters=20 seen_sha256=2d69726b5790c2667776dd22e9030437d8d89e938d6aeaa54f4d34232250b79c
2026-12-02 13:31:18 UTC  CROP  P01 P01_c02.jpg scan_box=782,127,906,186 size=700x333
2026-12-02 13:31:18 UTC  CROP  P20 P20_c01.jpg scan_box=301,1512,472,1588 size=700x311 on=G05
2026-12-02 13:33:41 UTC  APPLY  places=11 changed=7 page_sha256=f9935aa5a5b325bfee08fe5d2c8f3fe93d836335f887504e067c61a9c0ddea46 answers_sha256=ddda5e96a3e884752bc54066cc2a478af44b61acc5d2ad228b64d0c2b2435b52 unknown_commands=0
2026-12-02 13:33:41 UTC  DONE  all conditions hold
2026-12-02 13:44:03 UTC  APPLY  places=11 changed=7 page_sha256=f9935aa5a5b325bfee08fe5d2c8f3fe93d836335f887504e067c61a9c0ddea46 answers_sha256=6a949dbedf70d040f30d3b060a89ef38bc1c42ae755cf15f2469ff732d32ef58 unknown_commands=0
2026-12-02 13:44:03 UTC  DONE  all conditions hold
2026-12-02 13:45:18 UTC  DONE  all conditions hold
```
