# How the run worked: Q27_05_27_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_05_27_029

Page: cote 27, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:06 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=10
2026-12-02 12:36:23 UTC  CROP  P01 P01_c01.jpg scan_box=838,96,896,152 size=700x676
2026-12-02 12:36:23 UTC  CROP  P02 P02_c01.jpg scan_box=461,528,617,625 size=700x435
2026-12-02 12:36:24 UTC  CROP  P03 P03_c01.jpg scan_box=657,614,1131,720 size=700x157
2026-12-02 12:36:24 UTC  CROP  P03 P03_c02.jpg scan_box=426,740,839,926 size=700x315
2026-12-02 12:36:24 UTC  CROP  P04 P04_c01.jpg scan_box=88,1124,575,1262 size=700x198
2026-12-02 12:36:24 UTC  CROP  P04 P04_c02.jpg scan_box=559,1106,794,1238 size=700x393
2026-12-02 12:36:25 UTC  CROP  P05 P05_c01.jpg scan_box=472,1354,806,1453 size=700x207
2026-12-02 12:36:25 UTC  CROP  P06 P06_c01.jpg scan_box=163,1461,428,1644 size=700x483
2026-12-02 12:36:25 UTC  CROP  P06 P06_c02.jpg scan_box=434,1441,1070,1635 size=700x214
2026-12-02 12:36:25 UTC  CROP  P09 P09_c01.jpg scan_box=1084,1690,1197,1769 size=700x489
2026-12-02 12:36:25 UTC  CROP  P10 P10_c01.jpg scan_box=769,1784,965,1852 size=700x243
2026-12-02 12:36:26 UTC  CROP  P11 P11_c01.jpg scan_box=1313,432,1665,550 size=700x235 on=G02
2026-12-02 12:36:26 UTC  CROP  P11 P11_c02.jpg scan_box=1302,552,1645,739 size=700x382 on=G03
2026-12-02 12:38:14 UTC  READINGS  places=10 letters=19 seen_sha256=60a5847f273698a2079645479bb6eca7d3e558f0126064e7c51daa739d07326a
2026-12-02 12:39:59 UTC  CROP  X01 X01_c01.jpg scan_box=107,176,731,354 size=700x200 on=page.jpg
2026-12-02 12:42:24 UTC  APPLY  places=10 changed=3 page_sha256=400f69dff559f67efdb273078aa0a638175e1f7bba4e2fb65dd677ee61d2c527 answers_sha256=95b5b0235c2956d3e6011e3adc9a02c5ac1844db5c99f800b28d3b41fc865ac8 unknown_commands=0
2026-12-02 12:42:24 UTC  DONE  all conditions hold
2026-12-02 13:09:00 UTC  DONE  all conditions hold
```
