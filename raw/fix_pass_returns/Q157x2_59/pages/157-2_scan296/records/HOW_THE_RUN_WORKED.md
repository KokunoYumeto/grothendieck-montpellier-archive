# How the run worked: Q157x2_59_157-2_296

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_59_157-2_296

Page: cote 157-2, scan 296. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:33 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 15:46:12 UTC  CROP  P01 P01_c01.jpg scan_box=1206,85,1387,160 size=700x290
2026-12-03 15:46:13 UTC  CROP  P02 P02_c01.jpg scan_box=1098,158,1195,228 size=700x505
2026-12-03 15:46:14 UTC  CROP  P06 P06_c01.jpg scan_box=345,295,439,379 size=700x626
2026-12-03 15:46:14 UTC  CROP  P07 P07_c01.jpg scan_box=622,283,1077,365 size=700x126
2026-12-03 15:46:15 UTC  CROP  P09 P09_c01.jpg scan_box=1056,400,1291,463 size=700x188
2026-12-03 15:46:16 UTC  CROP  P12 P12_c01.jpg scan_box=764,847,1050,975 size=700x313
2026-12-03 15:46:17 UTC  CROP  P12 P12_c02.jpg scan_box=468,926,852,1123 size=700x359
2026-12-03 15:46:19 UTC  CROP  P13 P13_c01.jpg scan_box=1068,1149,1537,1264 size=700x172
2026-12-03 15:46:20 UTC  CROP  P17 P17_c01.jpg scan_box=958,1714,1458,1826 size=700x157
2026-12-03 15:46:21 UTC  CROP  P17 P17_c02.jpg scan_box=468,2007,1163,2154 size=700x148
2026-12-03 15:46:22 UTC  CROP  P18 P18_c01.jpg scan_box=5,1508,447,2032 size=590x700 on=G04
2026-12-03 15:48:34 UTC  CROP  P18 P18_c02.jpg scan_box=178,1492,455,1793 size=644x700 on=G04
2026-12-03 15:50:09 UTC  READINGS  places=9 letters=9 seen_sha256=62dc8e9c7977a0647885379cc9b2c74a3a3483c2b23c7af1157b383a2c69757c
2026-12-03 15:54:48 UTC  APPLY  places=9 changed=9 page_sha256=58f1fcb1145a468afd9223f67deaec2a0004f5195fdbbbc293009becb9f79118 answers_sha256=06c75be1dcfc6b66489e7185d9a3e3abecbfdf8ba49b257a8257050c28b49620 unknown_commands=0
2026-12-03 15:54:48 UTC  DONE  all conditions hold
```
