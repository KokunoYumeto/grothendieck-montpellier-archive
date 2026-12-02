# How the run worked: Q138_05_138_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_05_138_026

Page: cote 138, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:52 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=10
2026-12-02 12:38:43 UTC  CROP  P01 P01_c01.jpg scan_box=411,70,502,141 size=700x546
2026-12-02 12:38:43 UTC  CROP  P02 P02_c01.jpg scan_box=453,190,551,268 size=700x557
2026-12-02 12:38:43 UTC  CROP  P02 P02_c02.jpg scan_box=652,196,811,267 size=700x313
2026-12-02 12:38:43 UTC  CROP  P02 P02_c03.jpg scan_box=313,274,598,396 size=700x300
2026-12-02 12:38:43 UTC  CROP  P03 P03_c01.jpg scan_box=447,522,822,612 size=700x168
2026-12-02 12:38:44 UTC  CROP  P04 P04_c01.jpg scan_box=442,729,782,829 size=700x206
2026-12-02 12:38:44 UTC  CROP  P05 P05_c01.jpg scan_box=541,993,913,1111 size=700x222
2026-12-02 12:38:44 UTC  CROP  P05 P05_c02.jpg scan_box=475,1107,940,1235 size=700x193
2026-12-02 12:38:44 UTC  CROP  P06 P06_c01.jpg scan_box=567,1386,921,1499 size=700x223
2026-12-02 12:38:45 UTC  CROP  P06 P06_c02.jpg scan_box=995,1367,1194,1503 size=700x478
2026-12-02 12:38:45 UTC  CROP  P06 P06_c03.jpg scan_box=1174,1400,1494,1655 size=700x558
2026-12-02 12:38:45 UTC  CROP  P07 P07_c01.jpg scan_box=489,1705,877,1833 size=700x231
2026-12-02 12:40:19 UTC  READINGS  places=7 letters=14 seen_sha256=a67f8c1d7889bfe7071fc6218825b98cca6f98e8bf0d6bb9ac1c2f997e062bfd
2026-12-02 12:41:52 UTC  APPLY  places=7 changed=2 page_sha256=3f4b474dfde836a798bd75e718fe8ab2e37dfda6d2a7021d7c0d6a269c323dc3 answers_sha256=161c08b1f85bcd2b7d5801a20de32666e39f58886679554d984debaceff01662 unknown_commands=0
2026-12-02 12:41:52 UTC  DONE  all conditions hold
2026-12-02 13:17:05 UTC  DONE  all conditions hold
2026-12-02 13:18:48 UTC  DONE  all conditions hold
```
