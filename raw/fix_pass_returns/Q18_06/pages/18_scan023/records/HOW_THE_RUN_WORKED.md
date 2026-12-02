# How the run worked: Q18_06_18_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_06_18_023

Page: cote 18, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:50 UTC.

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
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:16 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 11:24:24 UTC  CROP  P01 P01_c01.jpg scan_box=334,477,513,576 size=700x387
2026-12-02 11:24:25 UTC  CROP  P02 P02_c01.jpg scan_box=757,467,995,577 size=700x324
2026-12-02 11:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=1406,464,1575,549 size=700x352
2026-12-02 11:24:25 UTC  CROP  P04 P04_c01.jpg scan_box=482,714,637,804 size=700x406
2026-12-02 11:24:25 UTC  CROP  P04 P04_c02.jpg scan_box=1050,711,1198,804 size=700x440
2026-12-02 11:24:25 UTC  CROP  P04 P04_c03.jpg scan_box=504,880,620,966 size=700x519
2026-12-02 11:24:25 UTC  CROP  P04 P04_c04.jpg scan_box=1061,884,1172,966 size=700x517
2026-12-02 11:24:26 UTC  CROP  P04 P04_c05.jpg scan_box=811,862,964,964 size=700x467
2026-12-02 11:24:26 UTC  CROP  P05 P05_c01.jpg scan_box=815,1127,1037,1220 size=700x293
2026-12-02 11:24:26 UTC  CROP  P06 P06_c01.jpg scan_box=1499,1110,1678,1251 size=700x551 on=page.jpg
2026-12-02 11:25:40 UTC  READINGS  places=6 letters=12 seen_sha256=9502ba18c970dd90798b550635fe8a3101bbf9218382fa8fdcbe872a1121d3d4
2026-12-02 11:29:41 UTC  APPLY  places=6 changed=4 page_sha256=35972732a498f0d99985e24c92c2f8d17c1c3f456ba5c3f8f8448ead86dab498 answers_sha256=ff9156f8bbef324b2ebc6b34974320ef5ded967d7f03ccbf6becf99d1c2dba69 unknown_commands=0
2026-12-02 11:29:41 UTC  DONE  all conditions hold
2026-12-02 12:04:50 UTC  DONE  all conditions hold
```
