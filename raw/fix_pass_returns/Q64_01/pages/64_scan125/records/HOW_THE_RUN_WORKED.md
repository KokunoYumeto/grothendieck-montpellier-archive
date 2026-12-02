# How the run worked: Q64_01_64_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_01_64_125

Page: cote 64, scan 125. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |

| decided by | places |
|---|---|
| SENSE | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:49 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-02 13:09:49 UTC  CROP  P01 P01_c01.jpg scan_box=163,54,435,199 size=700x373
2026-12-02 13:09:49 UTC  CROP  P01 P01_c02.jpg scan_box=180,397,452,569 size=700x443
2026-12-02 13:09:49 UTC  CROP  P02 P02_c01.jpg scan_box=186,646,541,814 size=700x331
2026-12-02 13:09:49 UTC  CROP  P02 P02_c02.jpg scan_box=990,613,1600,841 size=700x262
2026-12-02 13:09:49 UTC  CROP  P02 P02_c03.jpg scan_box=1284,782,1661,1009 size=700x421
2026-12-02 13:09:49 UTC  CROP  P03 P03_c01.jpg scan_box=1146,1191,1510,1378 size=700x360
2026-12-02 13:09:50 UTC  CROP  P03 P03_c02.jpg scan_box=961,1439,1173,1669 size=645x700
2026-12-02 13:09:50 UTC  CROP  P03 P03_c03.jpg scan_box=1177,1387,1657,1658 size=700x395
2026-12-02 13:09:50 UTC  CROP  P04 P04_c01.jpg scan_box=49,1740,657,1918 size=700x205
2026-12-02 13:09:50 UTC  CROP  P04 P04_c02.jpg scan_box=644,1874,1065,2014 size=700x233
2026-12-02 13:09:50 UTC  CROP  P04 P04_c03.jpg scan_box=1085,1834,1239,2021 size=576x700
2026-12-02 13:09:50 UTC  CROP  P05 P05_c01.jpg scan_box=1179,1664,1535,1825 size=700x317
2026-12-02 13:09:51 UTC  CROP  P06 P06_c01.jpg scan_box=321,2157,774,2305 size=700x229
2026-12-02 13:09:51 UTC  CROP  P06 P06_c02.jpg scan_box=767,2107,1222,2302 size=700x300
2026-12-02 13:11:29 UTC  READINGS  places=6 letters=12 seen_sha256=bbeea9d177b30c7c8209366f011f0ad432f67553fce6fdc6c4c5373be5f5a6bb
2026-12-02 13:15:04 UTC  APPLY  places=6 changed=5 page_sha256=9d1a98073d0313ed00fe31a3dcab49d0bcd3fd69fec1fab519295188fe535556 answers_sha256=54ab8ee3cca7cc7d705e97fc573b94586e8d52c24cf84c6629ea5eca16bf5657 unknown_commands=0
2026-12-02 13:15:04 UTC  DONE  all conditions hold
2026-12-02 13:23:30 UTC  DONE  all conditions hold
```
