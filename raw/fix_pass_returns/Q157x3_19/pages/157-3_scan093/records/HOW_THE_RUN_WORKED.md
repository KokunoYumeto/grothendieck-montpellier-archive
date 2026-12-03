# How the run worked: Q157x3_19_157-3_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_19_157-3_093

Page: cote 157-3, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:35 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 15:53:14 UTC  CROP  P01 P01_c01.jpg scan_box=1413,23,1677,191 size=700x445 on=page.jpg
2026-12-03 15:53:14 UTC  CROP  P02 P02_c01.jpg scan_box=1343,214,1432,302 size=700x692
2026-12-03 15:53:15 UTC  CROP  P03 P03_c01.jpg scan_box=1168,283,1400,364 size=700x244
2026-12-03 15:53:15 UTC  CROP  P04 P04_c01.jpg scan_box=537,676,837,780 size=700x243
2026-12-03 15:53:15 UTC  CROP  P07 P07_c01.jpg scan_box=1350,852,1551,948 size=700x334
2026-12-03 15:53:15 UTC  CROP  P10 P10_c01.jpg scan_box=633,1211,1034,1346 size=700x236
2026-12-03 15:54:19 UTC  READINGS  places=6 letters=6 seen_sha256=0b1133c8fe0c08f226e2916393881fec9711c6f8613879a4fd35fefb3c4cb783
2026-12-03 15:55:31 UTC  APPLY  places=6 changed=5 page_sha256=ba771b366104e86d3447127449451e7330fc8237d99aa60e27ec344f044d1397 answers_sha256=55dc4a81047c4a20378ed33e8564fcffa907345b8f3ac8ff73dc896aa57799c9 unknown_commands=0
2026-12-03 15:55:31 UTC  DONE  all conditions hold
```
