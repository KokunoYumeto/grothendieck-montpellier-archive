# How the run worked: Q157x2_61_157-2_303

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_61_157-2_303

Page: cote 157-2, scan 303. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:09 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=21
2026-12-03 15:44:02 UTC  CROP  P01 P01_c01.jpg scan_box=1000,75,1090,148 size=700x568
2026-12-03 15:44:02 UTC  CROP  P03 P03_c01.jpg scan_box=817,250,1156,335 size=700x176
2026-12-03 15:44:03 UTC  CROP  P03 P03_c02.jpg scan_box=1197,227,1635,440 size=700x340
2026-12-03 15:44:03 UTC  CROP  P07 P07_c01.jpg scan_box=493,847,1001,1022 size=700x241
2026-12-03 15:44:03 UTC  CROP  P10 P10_c01.jpg scan_box=1284,1069,1632,1186 size=700x235
2026-12-03 15:44:03 UTC  CROP  P11 P11_c01.jpg scan_box=722,1213,939,1301 size=700x284
2026-12-03 15:44:04 UTC  CROP  P17 P17_c01.jpg scan_box=664,1884,807,1972 size=700x431
2026-12-03 15:44:04 UTC  CROP  P17 P17_c02.jpg scan_box=920,1869,1064,1982 size=700x549
2026-12-03 15:44:04 UTC  CROP  P20 P20_c01.jpg scan_box=847,2150,1214,2222 size=700x137
2026-12-03 15:44:04 UTC  CROP  P21 P21_c01.jpg scan_box=704,2233,974,2309 size=700x197
2026-12-03 15:44:05 UTC  CROP  X01 X01_c01.jpg scan_box=1417,445,1638,563 size=700x374 on=G01
2026-12-03 15:45:21 UTC  READINGS  places=8 letters=8 seen_sha256=c7fde8ffa4714fd1c29d73ccfb2667352b55b260ccacad520ef2a2cb617a3ccb
2026-12-03 15:47:47 UTC  APPLY  places=8 changed=7 page_sha256=c75bc763bb3b50fa7d4a36ca30eba38c4f016299e349c55ce4997f2500729fc6 answers_sha256=251f56042e95845882f012a4f5f824eead468e018cd91a8c3c82b825799ea1c6 unknown_commands=0
2026-12-03 15:47:48 UTC  DONE  all conditions hold
```
