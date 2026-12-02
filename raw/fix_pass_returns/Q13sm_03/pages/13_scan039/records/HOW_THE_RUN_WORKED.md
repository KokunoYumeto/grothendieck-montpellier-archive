# How the run worked: Q13sm_03_13_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q13sm_03_13_039

Page: cote 13, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:33 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=39
2026-12-02 15:40:34 UTC  CROP  P02 P02_c01.jpg scan_box=1527,125,1657,224 size=700x533
2026-12-02 15:40:35 UTC  CROP  P10 P10_c01.jpg scan_box=599,517,742,595 size=700x382
2026-12-02 15:40:35 UTC  CROP  P13 P13_c01.jpg scan_box=209,906,314,977 size=700x473
2026-12-02 15:40:35 UTC  CROP  P17 P17_c01.jpg scan_box=409,958,698,1045 size=700x211
2026-12-02 15:40:35 UTC  CROP  P19 P19_c01.jpg scan_box=192,1164,288,1233 size=700x503
2026-12-02 15:40:35 UTC  CROP  P21 P21_c01.jpg scan_box=465,1308,677,1390 size=700x271
2026-12-02 15:40:35 UTC  CROP  P22 P22_c01.jpg scan_box=863,1296,995,1399 size=700x546
2026-12-02 15:40:36 UTC  CROP  P25 P25_c01.jpg scan_box=1390,1436,1605,1537 size=700x329
2026-12-02 15:40:36 UTC  CROP  P27 P27_c01.jpg scan_box=585,1714,685,1812 size=700x686
2026-12-02 15:40:36 UTC  CROP  P29 P29_c01.jpg scan_box=1163,1681,1309,1768 size=700x417
2026-12-02 15:40:36 UTC  CROP  P37 P37_c01.jpg scan_box=820,1978,1103,2065 size=700x215
2026-12-02 15:42:11 UTC  READINGS  places=11 letters=12 seen_sha256=2f0f08779bc15c2fbea1dd145b48e2e897925eb21a1fbb76e38471eb4f820e29
2026-12-02 15:43:27 UTC  CROP  P25 P25_c02.jpg scan_box=253,1627,394,1706 size=700x392
2026-12-02 15:43:27 UTC  CROP  P17 P17_c02.jpg scan_box=546,964,654,1033 size=700x447
2026-12-02 15:43:28 UTC  CROP  X01 X01_c01.jpg scan_box=306,442,408,514 size=700x494 on=G01
2026-12-02 15:43:28 UTC  CROP  X02 X02_c01.jpg scan_box=762,872,868,951 size=700x522 on=G02
2026-12-02 15:45:32 UTC  APPLY  places=11 changed=7 page_sha256=1881c6ced2fdc56670c2d8a8bbde51a6abd68fdad89db5512c620ec372701065 answers_sha256=7d3a2606657f8a88853fde3654ad43fe8f00609ac90b12cb400569a6b3fb423e unknown_commands=0
2026-12-02 15:45:32 UTC  DONE  all conditions hold
```
