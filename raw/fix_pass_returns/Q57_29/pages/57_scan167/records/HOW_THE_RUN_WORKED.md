# How the run worked: Q57_29_57_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_29_57_167

Page: cote 57, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:21 UTC.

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
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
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
2026-12-03 15:15:34 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=9
2026-12-03 15:16:30 UTC  CROP  P02 P02_c01.jpg scan_box=502,31,961,120 size=700x136
2026-12-03 15:16:31 UTC  CROP  P03 P03_c01.jpg scan_box=635,338,905,401 size=700x163
2026-12-03 15:16:31 UTC  CROP  P05 P05_c01.jpg scan_box=1130,381,1408,473 size=700x232
2026-12-03 15:16:31 UTC  CROP  P05 P05_c02.jpg scan_box=1408,383,1656,477 size=700x265
2026-12-03 15:16:31 UTC  CROP  P06 P06_c01.jpg scan_box=815,476,1115,543 size=700x156
2026-12-03 15:16:31 UTC  CROP  P08 P08_c01.jpg scan_box=1186,740,1501,811 size=700x158
2026-12-03 15:16:32 UTC  CROP  P09 P09_c01.jpg scan_box=233,884,770,1031 size=700x192
2026-12-03 15:16:32 UTC  CROP  X01 X01_c01.jpg scan_box=723,675,843,755 size=700x467 on=G03
2026-12-03 15:17:28 UTC  READINGS  places=6 letters=12 seen_sha256=f65cb83a9dd86950f2ebd375d183c94453b1335c460d9b33475d0548453b9c7c
2026-12-03 15:19:27 UTC  APPLY  places=6 changed=5 page_sha256=ca962937815d0ee5ec2727ca23e2fa6a3439b976a88afe543de30d95df965613 answers_sha256=e073a0e801efce5209691e503caa78cd6638b5455d8d71adf8c4c7550bb41f49 unknown_commands=0
2026-12-03 15:19:28 UTC  DONE  all conditions hold
2026-12-03 15:28:21 UTC  DONE  all conditions hold
```
