# How the run worked: P79_27_79_256

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_27_79_256

Page: cote 79, scan 256. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:55 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=18
2026-12-02 08:19:19 UTC  CROP  P01 P01_c01.jpg scan_box=514,52,633,232 size=463x700
2026-12-02 08:19:19 UTC  CROP  P01 P01_c02.jpg scan_box=865,10,1107,137 size=700x367
2026-12-02 08:19:19 UTC  CROP  P02 P02_c01.jpg scan_box=971,229,1098,329 size=700x551
2026-12-02 08:19:19 UTC  CROP  P03 P03_c01.jpg scan_box=1224,227,1379,328 size=700x456
2026-12-02 08:19:19 UTC  CROP  P04 P04_c01.jpg scan_box=958,346,1054,406 size=700x438
2026-12-02 08:19:19 UTC  CROP  P05 P05_c01.jpg scan_box=691,394,904,554 size=700x526
2026-12-02 08:19:20 UTC  CROP  P06 P06_c01.jpg scan_box=557,637,830,887 size=700x641
2026-12-02 08:19:20 UTC  CROP  P06 P06_c02.jpg scan_box=857,619,1277,846 size=700x378
2026-12-02 08:19:20 UTC  CROP  P06 P06_c03.jpg scan_box=1168,540,1604,860 size=700x514
2026-12-02 08:19:20 UTC  CROP  P07 P07_c01.jpg scan_box=420,898,644,979 size=700x253
2026-12-02 08:19:20 UTC  CROP  P08 P08_c01.jpg scan_box=568,955,1165,1108 size=700x179
2026-12-02 08:19:21 UTC  CROP  P09 P09_c01.jpg scan_box=723,1106,905,1201 size=700x365
2026-12-02 08:19:21 UTC  CROP  P11 P11_c01.jpg scan_box=406,1306,514,1375 size=700x447
2026-12-02 08:19:21 UTC  CROP  P12 P12_c01.jpg scan_box=522,1513,1022,1660 size=700x206
2026-12-02 08:19:21 UTC  CROP  P15 P15_c01.jpg scan_box=1218,1732,1652,1852 size=700x194
2026-12-02 08:19:21 UTC  CROP  P16 P16_c01.jpg scan_box=738,1963,945,2092 size=700x436
2026-12-02 08:19:22 UTC  CROP  P16 P16_c02.jpg scan_box=551,2159,803,2230 size=700x197
2026-12-02 08:19:22 UTC  CROP  P16 P16_c03.jpg scan_box=776,2099,1148,2172 size=700x137
2026-12-02 08:20:56 UTC  READINGS  places=13 letters=26 seen_sha256=15030627e7f60dbc1ed6cc898415868665d7f3cf7798ff7bcf3ac8a5e1d80fba
2026-12-02 08:23:13 UTC  APPLY  places=13 changed=6 page_sha256=c7794c1c864628a90fe6441b0ec34f5fca0524af3a87ca5b61fa09dc932008d6 answers_sha256=b1574ae7f1e77900239518238ca9558902273f11006425b0f33cd20e9533c201 unknown_commands=0
2026-12-02 08:23:13 UTC  DONE  all conditions hold
2026-12-02 08:32:18 UTC  READINGS  places=13 letters=26 seen_sha256=553bec0643532ff458e86447ff16d94e4b6eaab9eaacd9ebc7252c283157908a
2026-12-02 08:32:18 UTC  APPLY  places=13 changed=6 page_sha256=c7794c1c864628a90fe6441b0ec34f5fca0524af3a87ca5b61fa09dc932008d6 answers_sha256=bcbab056ec5fd09773accb5b509f040d7be593b770808a585505bce54f253653 unknown_commands=0
2026-12-02 08:32:19 UTC  DONE  all conditions hold
2026-12-02 08:35:59 UTC  DONE  all conditions hold
```
