# How the run worked: Q19_07_19_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_07_19_037

Page: cote 19, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:23 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=6
2026-12-02 12:02:28 UTC  CROP  P01 P01_c01.jpg scan_box=554,140,826,266 size=700x324
2026-12-02 12:02:28 UTC  CROP  P02 P02_c01.jpg scan_box=1034,295,1381,416 size=700x244
2026-12-02 12:02:28 UTC  CROP  P03 P03_c01.jpg scan_box=361,608,979,713 size=700x119
2026-12-02 12:02:29 UTC  CROP  P03 P03_c02.jpg scan_box=1406,808,1601,897 size=700x319
2026-12-02 12:02:29 UTC  CROP  P03 P03_c03.jpg scan_box=361,995,564,1107 size=700x386
2026-12-02 12:02:29 UTC  CROP  P03 P03_c04.jpg scan_box=960,989,1294,1093 size=700x218
2026-12-02 12:02:29 UTC  CROP  P04 P04_c01.jpg scan_box=361,1318,676,1397 size=700x176
2026-12-02 12:02:30 UTC  CROP  P05 P05_c01.jpg scan_box=1282,1429,1671,1530 size=700x182 on=G04
2026-12-02 12:02:30 UTC  CROP  P06 P06_c01.jpg scan_box=936,1790,1665,1981 size=700x183
2026-12-02 12:03:15 UTC  CROP  P03 P03_c05.jpg scan_box=783,489,938,604 size=700x519
2026-12-02 12:03:58 UTC  READINGS  places=6 letters=12 seen_sha256=05069f8b71829c31650b45739c9c3644914e831d0ec9cb34e1ae2b8d5e0d3f1b
2026-12-02 12:06:46 UTC  APPLY  places=6 changed=5 page_sha256=bc9893b6d5449b53d44c29b08ea0abe4e5524e12754f1a33c6cbe5cbac20c33d answers_sha256=bf685d6600a5891cf29c582ecee19152a2a263b8f925a79780444cc6aa8d699e unknown_commands=0
2026-12-02 12:06:46 UTC  DONE  all conditions hold
2026-12-02 12:43:22 UTC  DONE  all conditions hold
2026-12-02 12:45:38 UTC  DONE  all conditions hold
```
