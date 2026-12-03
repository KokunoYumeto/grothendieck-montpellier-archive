# How the run worked: Q156x9_03_156-9_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_03_156-9_016

Page: cote 156-9, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 12:53:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:45:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-03 12:47:50 UTC  CROP  P01 P01_c01.jpg scan_box=608,117,711,198 size=700x550
2026-12-03 12:47:51 UTC  CROP  P02 P02_c01.jpg scan_box=879,99,957,193 size=581x700
2026-12-03 12:47:51 UTC  CROP  P03 P03_c01.jpg scan_box=1208,87,1657,200 size=700x176
2026-12-03 12:47:52 UTC  CROP  P04 P04_c01.jpg scan_box=1010,293,1552,382 size=700x115
2026-12-03 12:47:52 UTC  CROP  P05 P05_c01.jpg scan_box=337,370,702,461 size=700x175
2026-12-03 12:47:52 UTC  CROP  P05 P05_c02.jpg scan_box=682,375,1163,467 size=700x134
2026-12-03 12:47:53 UTC  CROP  P06 P06_c01.jpg scan_box=282,454,754,562 size=700x160
2026-12-03 12:47:53 UTC  CROP  P07 P07_c01.jpg scan_box=1181,528,1550,622 size=700x178
2026-12-03 12:47:54 UTC  CROP  P07 P07_c02.jpg scan_box=298,702,945,839 size=700x148
2026-12-03 12:47:54 UTC  CROP  P08 P08_c01.jpg scan_box=507,1012,833,1123 size=700x238
2026-12-03 12:47:54 UTC  CROP  P08 P08_c02.jpg scan_box=833,975,1292,1109 size=700x204
2026-12-03 12:47:55 UTC  CROP  P08 P08_c03.jpg scan_box=1345,975,1639,1083 size=700x257
2026-12-03 12:47:55 UTC  CROP  P09 P09_c01.jpg scan_box=1041,1120,1218,1215 size=700x376
2026-12-03 12:47:55 UTC  CROP  P10 P10_c01.jpg scan_box=515,1262,789,1365 size=700x263 on=G04
2026-12-03 12:47:56 UTC  CROP  P10 P10_c02.jpg scan_box=811,1239,1238,1347 size=700x177 on=G04
2026-12-03 12:47:56 UTC  CROP  P10 P10_c03.jpg scan_box=1314,1233,1648,1328 size=700x199 on=G04
2026-12-03 12:47:57 UTC  CROP  P11 P11_c01.jpg scan_box=594,1382,1217,1481 size=700x111
2026-12-03 12:49:22 UTC  READINGS  places=11 letters=21 seen_sha256=02420c82a905bd12ccb4a179dbf0dac1ebd14bcab4b719c828a6448dd7a92b40
2026-12-03 12:53:58 UTC  APPLY  places=11 changed=9 page_sha256=4e6e55f379e4b4dd61ed0dc49812571aea0925a7f6de70411ed124c6429ba274 answers_sha256=a31cd70b18d5325549320e1bfb4a051877fdb0ceb12e5759bb9b0267185b1b91 unknown_commands=0
2026-12-03 12:53:58 UTC  DONE  all conditions hold
```
