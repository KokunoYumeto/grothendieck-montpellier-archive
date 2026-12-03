# How the run worked: Q57_05_57_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_05_57_048

Page: cote 57, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:19 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-03 15:19:25 UTC  CROP  P02 P02_c01.jpg scan_box=570,157,855,249 size=700x226
2026-12-03 15:19:26 UTC  CROP  P04 P04_c01.jpg scan_box=291,264,404,326 size=700x384
2026-12-03 15:19:26 UTC  CROP  P05 P05_c01.jpg scan_box=321,826,1040,965 size=700x135
2026-12-03 15:19:27 UTC  CROP  P05 P05_c02.jpg scan_box=572,623,1292,736 size=700x110
2026-12-03 15:19:28 UTC  CROP  P06 P06_c01.jpg scan_box=1057,1263,1546,1367 size=700x149
2026-12-03 15:19:28 UTC  CROP  P06 P06_c02.jpg scan_box=551,1385,820,1476 size=700x237
2026-12-03 15:19:29 UTC  CROP  P08 P08_c01.jpg scan_box=1025,1682,1171,1771 size=700x427
2026-12-03 15:19:30 UTC  CROP  P10 P10_c01.jpg scan_box=1043,1793,1223,1865 size=700x280
2026-12-03 15:19:30 UTC  CROP  P11 P11_c01.jpg scan_box=1348,1782,1494,1865 size=700x398
2026-12-03 15:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=715,1864,891,1956 size=700x366
2026-12-03 15:19:31 UTC  CROP  P14 P14_c01.jpg scan_box=708,1974,828,2061 size=700x508
2026-12-03 15:19:32 UTC  CROP  P16 P16_c01.jpg scan_box=36,1069,384,1344 size=700x553 on=G03
2026-12-03 15:21:10 UTC  READINGS  places=10 letters=20 seen_sha256=b5b96addc2d7e7028168a949630a7769c1f8c6ee9af66e9e7c18421d113440e8
2026-12-03 15:25:49 UTC  APPLY  places=10 changed=4 page_sha256=e81589c3a88951514e0c943fed981f1ebc30974dbce8180a4cc17e7305dbc85c answers_sha256=6202d4ae6d3ce0aa481f6d008a725a04a68b77bc637b30b54923fca5d001f97a unknown_commands=0
2026-12-03 15:25:49 UTC  DONE  all conditions hold
2026-12-03 15:26:24 UTC  DONE  all conditions hold
```
