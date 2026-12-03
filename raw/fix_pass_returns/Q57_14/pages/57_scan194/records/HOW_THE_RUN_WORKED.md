# How the run worked: Q57_14_57_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_14_57_194

Page: cote 57, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 14:09:35 UTC.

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
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:26 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=7
2026-12-03 14:06:23 UTC  CROP  P01 P01_c01.jpg scan_box=1294,128,1552,194 size=700x179
2026-12-03 14:06:23 UTC  CROP  P03 P03_c01.jpg scan_box=1017,335,1201,418 size=700x316
2026-12-03 14:06:23 UTC  CROP  P03 P03_c02.jpg scan_box=1202,370,1280,411 size=700x368
2026-12-03 14:06:23 UTC  CROP  P03 P03_c03.jpg scan_box=1420,343,1612,427 size=700x306
2026-12-03 14:06:23 UTC  CROP  P04 P04_c01.jpg scan_box=1088,462,1345,535 size=700x199
2026-12-03 14:06:24 UTC  CROP  P05 P05_c01.jpg scan_box=1308,823,1405,886 size=700x455
2026-12-03 14:06:24 UTC  CROP  P06 P06_c01.jpg scan_box=831,1020,983,1105 size=700x391
2026-12-03 14:06:24 UTC  CROP  P07 P07_c01.jpg scan_box=774,1239,1069,1316 size=700x183
2026-12-03 14:07:04 UTC  READINGS  places=6 letters=10 seen_sha256=11ed256ddf19f17e9388de1d1de9b8ace1169a79fe1e6289a0e3ce9d91d80bf5
2026-12-03 14:09:35 UTC  APPLY  places=6 changed=4 page_sha256=a026c5b7174969640f039dd4009f2d08e854a3f3510bd7f4ca45d52fa9c198a9 answers_sha256=c56421b786e1f72bad9ebf8070c95b1f440ce7b040a30798d144ddfde6cf1b52 unknown_commands=0
2026-12-03 14:09:35 UTC  DONE  all conditions hold
```
