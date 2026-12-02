# How the run worked: Q161x6_01_161-6_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_01_161-6_007

Page: cote 161-6, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:36 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=10
2026-12-02 09:25:22 UTC  CROP  P01 P01_c01.jpg scan_box=369,102,519,179 size=700x359
2026-12-02 09:25:22 UTC  CROP  P04 P04_c01.jpg scan_box=580,307,846,384 size=700x203
2026-12-02 09:25:22 UTC  CROP  P04 P04_c02.jpg scan_box=848,314,1035,384 size=700x262
2026-12-02 09:25:22 UTC  CROP  P05 P05_c01.jpg scan_box=570,504,706,563 size=700x304
2026-12-02 09:25:22 UTC  CROP  P05 P05_c02.jpg scan_box=1027,570,1208,638 size=700x263
2026-12-02 09:25:22 UTC  CROP  P05 P05_c03.jpg scan_box=1307,723,1453,779 size=700x268
2026-12-02 09:25:23 UTC  CROP  P06 P06_c01.jpg scan_box=880,1137,1220,1198 size=700x126
2026-12-02 09:25:23 UTC  CROP  P07 P07_c01.jpg scan_box=514,1267,658,1332 size=700x316
2026-12-02 09:25:23 UTC  CROP  P07 P07_c02.jpg scan_box=797,1260,930,1329 size=700x363
2026-12-02 09:25:23 UTC  CROP  P08 P08_c01.jpg scan_box=914,1268,1090,1332 size=700x255
2026-12-02 09:25:23 UTC  CROP  P09 P09_c01.jpg scan_box=812,1422,1194,1525 size=700x189
2026-12-02 09:25:23 UTC  CROP  P10 P10_c01.jpg scan_box=638,1538,867,1604 size=700x202
2026-12-02 09:25:24 UTC  CROP  P10 P10_c02.jpg scan_box=895,1540,1150,1601 size=700x167
2026-12-02 09:26:15 UTC  READINGS  places=8 letters=16 seen_sha256=2d3c1949371f585cfd6e79e1820fc781d6ce081252f1d770cba41640ac74ae2e
2026-12-02 09:28:43 UTC  APPLY  places=8 changed=3 page_sha256=4d5deb6bd99b3ac26d5f044a3cc7030d42ffbd9a334e4cfe67291f5039449aad answers_sha256=6e4fdd42f495fcf6d0be03b1ab1ea00502e75e2043f81768e8755e2abd23d9cf unknown_commands=0
2026-12-02 09:28:43 UTC  DONE  all conditions hold
2026-12-02 09:46:44 UTC  APPLY  places=8 changed=3 page_sha256=4d5deb6bd99b3ac26d5f044a3cc7030d42ffbd9a334e4cfe67291f5039449aad answers_sha256=c2e5804ddf5d0028456c3453b7df7c806379fa94f8b7d32e405c27928be394eb unknown_commands=0
2026-12-02 09:46:45 UTC  DONE  all conditions hold
2026-12-02 09:48:00 UTC  DONE  all conditions hold
```
