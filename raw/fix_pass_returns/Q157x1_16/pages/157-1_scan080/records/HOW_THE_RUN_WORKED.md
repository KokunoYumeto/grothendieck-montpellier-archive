# How the run worked: Q157x1_16_157-1_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_16_157-1_080

Page: cote 157-1, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 17:15:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:09:53 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=10
2026-12-03 17:10:55 UTC  CROP  P01 P01_c01.jpg scan_box=510,443,1080,616 size=700x212 on=G02
2026-12-03 17:10:55 UTC  CROP  P02 P02_c01.jpg scan_box=375,731,1000,838 size=700x120
2026-12-03 17:10:56 UTC  CROP  P02 P02_c02.jpg scan_box=1109,897,1670,1018 size=700x151
2026-12-03 17:10:56 UTC  CROP  P05 P05_c01.jpg scan_box=1132,1432,1428,1545 size=700x267
2026-12-03 17:10:56 UTC  CROP  P05 P05_c02.jpg scan_box=1406,1402,1666,1537 size=700x363
2026-12-03 17:10:56 UTC  CROP  P06 P06_c01.jpg scan_box=245,1690,447,1783 size=700x322
2026-12-03 17:10:56 UTC  CROP  P08 P08_c01.jpg scan_box=499,1759,737,1879 size=700x353 on=G04
2026-12-03 17:10:57 UTC  CROP  P08 P08_c02.jpg scan_box=762,1740,1051,1879 size=700x337 on=G04
2026-12-03 17:11:57 UTC  READINGS  places=5 letters=5 seen_sha256=415d9bef93d753c461d73d2190e328177f6b19a546350fbea23de7829aaa844d
2026-12-03 17:14:36 UTC  CROP  P03 P03_c01.jpg scan_box=337,1273,487,1395 size=700x569
2026-12-03 17:15:47 UTC  APPLY  places=5 changed=4 page_sha256=3ef54714c2b27e5e6c810dde11e7251c2e1eff51670e613a456590fb150ac18d answers_sha256=4dfc2c5c36f7c6afc49d12cb5c67d540a067ef1902aba9aa6bda0abb7a76b881 unknown_commands=0
2026-12-03 17:15:47 UTC  DONE  all conditions hold
```
