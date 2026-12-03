# How the run worked: Q59_05_59_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_05_59_005

Page: cote 59, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:16 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=21
2026-12-03 15:11:48 UTC  CROP  P01 P01_c01.jpg scan_box=474,80,845,201 size=700x228
2026-12-03 15:11:49 UTC  CROP  P01 P01_c02.jpg scan_box=862,77,1137,192 size=700x293
2026-12-03 15:11:49 UTC  CROP  P02 P02_c01.jpg scan_box=1394,207,1645,292 size=700x237
2026-12-03 15:11:49 UTC  CROP  P04 P04_c01.jpg scan_box=971,408,1265,514 size=700x252
2026-12-03 15:11:49 UTC  CROP  P05 P05_c01.jpg scan_box=1258,406,1644,511 size=700x190
2026-12-03 15:11:50 UTC  CROP  P06 P06_c01.jpg scan_box=527,527,907,653 size=700x232
2026-12-03 15:11:50 UTC  CROP  P06 P06_c02.jpg scan_box=987,532,1264,647 size=700x291
2026-12-03 15:11:50 UTC  CROP  P09 P09_c01.jpg scan_box=557,970,891,1080 size=700x231
2026-12-03 15:11:50 UTC  CROP  P09 P09_c02.jpg scan_box=901,942,1386,1066 size=700x179
2026-12-03 15:11:50 UTC  CROP  P12 P12_c01.jpg scan_box=233,1288,466,1395 size=700x321
2026-12-03 15:11:51 UTC  CROP  P14 P14_c01.jpg scan_box=202,1397,297,1494 size=686x700 on=M01
2026-12-03 15:11:51 UTC  CROP  P16 P16_c01.jpg scan_box=220,1482,528,1570 size=700x200
2026-12-03 15:11:51 UTC  CROP  P21 P21_c01.jpg scan_box=615,1976,1203,2101 size=700x149
2026-12-03 15:11:51 UTC  CROP  P21 P21_c02.jpg scan_box=1205,1965,1651,2091 size=700x198
2026-12-03 15:11:51 UTC  CROP  P22 P22_c01.jpg scan_box=77,530,276,877 size=401x700 on=G02
2026-12-03 15:13:09 UTC  CROP  P09 P09_c03.jpg scan_box=645,1060,1062,1121 size=700x102
2026-12-03 15:13:10 UTC  CROP  P22 P22_c02.jpg scan_box=26,1439,182,1604 size=662x700
2026-12-03 15:13:37 UTC  READINGS  places=14 letters=27 seen_sha256=af0c2a6b86152fcf6aef69a1c63cdc707db9d91c1e7fdef1825e2ab22fc06f97
2026-12-03 15:15:17 UTC  APPLY  places=14 changed=5 page_sha256=9c2385a8d92bccdf2aca088cc3f40a7d3405b8a49f769f480b1f561c740983c7 answers_sha256=058903baf3885e11e29ec50190a6018937eb1d1d858450a1ac7eb89666cad8f3 unknown_commands=0
2026-12-03 15:15:17 UTC  DONE  all conditions hold
2026-12-03 15:21:43 UTC  DONE  all conditions hold
```
