# How the run worked: Q31_02_31_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_02_31_062

Page: cote 31, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:40 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=13
2026-12-02 11:45:45 UTC  CROP  P01 P01_c01.jpg scan_box=595,252,688,312 size=700x452
2026-12-02 11:45:46 UTC  CROP  P03 P03_c01.jpg scan_box=289,330,596,443 size=700x258 on=page.jpg
2026-12-02 11:45:46 UTC  CROP  P04 P04_c01.jpg scan_box=1229,355,1332,413 size=700x394
2026-12-02 11:45:47 UTC  CROP  P05 P05_c01.jpg scan_box=1363,352,1437,400 size=700x454
2026-12-02 11:45:47 UTC  CROP  P06 P06_c01.jpg scan_box=670,446,903,513 size=700x201
2026-12-02 11:45:48 UTC  CROP  P06 P06_c02.jpg scan_box=921,442,1266,515 size=700x148
2026-12-02 11:45:48 UTC  CROP  P08 P08_c01.jpg scan_box=969,644,1328,726 size=700x160
2026-12-02 11:45:48 UTC  CROP  P09 P09_c01.jpg scan_box=361,749,446,814 size=700x535
2026-12-02 11:45:49 UTC  CROP  P10 P10_c01.jpg scan_box=1356,730,1437,780 size=700x432
2026-12-02 11:45:50 UTC  CROP  P13 P13_c01.jpg scan_box=777,1052,886,1137 size=700x546
2026-12-02 11:45:50 UTC  CROP  P14 P14_c01.jpg scan_box=772,1771,874,1885 size=626x700 on=page.jpg
2026-12-02 11:45:51 UTC  CROP  P14 P14_c02.jpg scan_box=116,165,229,362 size=402x700 on=page.jpg
2026-12-02 11:45:51 UTC  CROP  P14 P14_c03.jpg scan_box=136,2178,266,2279 size=700x544 on=page.jpg
2026-12-02 11:47:50 UTC  READINGS  places=12 letters=22 seen_sha256=7a02f83c72a3d5aa93df759aa76c340574d201ac319fc42682c2755a5c5900ee
2026-12-02 11:50:19 UTC  CROP  X01 X01_c01.jpg scan_box=971,634,1079,725 size=700x590 on=G02
2026-12-02 11:51:09 UTC  APPLY  places=12 changed=5 page_sha256=fb681f04df12f3f04a2e6a307c6eb7ba0a830bac10f80b7fcc071e9c35fa821a answers_sha256=cde130261d0f62160501128fff001a51e7a1d667dd8d065df6447bafd40550b1 unknown_commands=0
2026-12-02 11:51:09 UTC  DONE  all conditions hold
2026-12-02 12:05:30 UTC  DONE  all conditions hold
```
