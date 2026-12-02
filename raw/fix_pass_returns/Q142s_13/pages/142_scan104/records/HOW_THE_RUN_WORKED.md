# How the run worked: Q142s_13_142_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_13_142_104

Page: cote 142, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 16:36:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:31:20 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=19
2026-12-02 16:31:44 UTC  CROP  P01 P01_c01.jpg scan_box=506,52,891,195 size=700x260
2026-12-02 16:31:44 UTC  CROP  P02 P02_c01.jpg scan_box=868,77,964,157 size=700x583
2026-12-02 16:31:44 UTC  CROP  P03 P03_c01.jpg scan_box=1087,68,1210,170 size=700x580
2026-12-02 16:31:44 UTC  CROP  P06 P06_c01.jpg scan_box=730,328,1160,445 size=700x190
2026-12-02 16:31:44 UTC  CROP  P08 P08_c01.jpg scan_box=966,468,1310,554 size=700x175
2026-12-02 16:31:44 UTC  CROP  P08 P08_c02.jpg scan_box=1314,463,1650,539 size=700x158
2026-12-02 16:31:45 UTC  CROP  P15 P15_c01.jpg scan_box=328,1447,639,1599 size=700x342
2026-12-02 16:31:45 UTC  CROP  P04 P04_c01.jpg scan_box=695,195,779,271 size=700x633 on=G01
2026-12-02 16:32:38 UTC  READINGS  places=6 letters=9 seen_sha256=eb6f8ec76034c809c86df6c5f52ed312788f3dd9b27f417a3ab3cc1beda96f1a
2026-12-02 16:35:42 UTC  APPLY  places=6 changed=2 page_sha256=1bde1b10b5eecf08dbe3958b6741a93c5831f261cd04c5b95fbdc735f9aa3309 answers_sha256=452458dd7141de3582e0a660a42f47c5f4bcdb7e5e2e66bb40e386e615aa631e unknown_commands=0
2026-12-02 16:35:42 UTC  DONE  all conditions hold
2026-12-02 16:36:42 UTC  DONE  all conditions hold
```
