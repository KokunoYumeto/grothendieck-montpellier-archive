# How the run worked: Q134x2_10_134-2_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_10_134-2_070

Page: cote 134-2, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:45 UTC  PLACES  places=2 pictures=5 his=0 placed_by_map=10
2026-12-02 13:04:15 UTC  CROP  P03 P03_c01.jpg scan_box=1349,742,1465,791 size=700x296
2026-12-02 13:04:15 UTC  CROP  P04 P04_c01.jpg scan_box=1438,735,1608,799 size=700x264
2026-12-02 13:04:16 UTC  CROP  P01 P01_c01.jpg scan_box=807,342,974,388 size=700x193
2026-12-02 13:04:28 UTC  READINGS  places=2 letters=4 seen_sha256=0ba3575158b33a2305154dadd28a676876805c6fff22ace44cfc5689bd1d5aed
2026-12-02 13:04:58 UTC  CROP  P09 P09_c01.jpg scan_box=1133,2064,1531,2117 size=700x93
2026-12-02 13:05:24 UTC  APPLY  places=2 changed=0 page_sha256=804d64134495e33daf374c05ec1fe6894f23c08febb6aa068c4dd0d76dc212cc answers_sha256=6b54b05a8d7d0d783fa5f2d16b9bd760b62518e25d841de42ffd67b85b8e457c unknown_commands=0
2026-12-02 13:05:24 UTC  DONE  all conditions hold
2026-12-02 13:23:56 UTC  DONE  all conditions hold
```
