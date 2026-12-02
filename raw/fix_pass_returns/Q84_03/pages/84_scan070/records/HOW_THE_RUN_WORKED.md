# How the run worked: Q84_03_84_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_03_84_070

Page: cote 84, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:55 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-02 12:34:16 UTC  CROP  P01 P01_c01.jpg scan_box=586,217,906,454 size=700x518
2026-12-02 12:34:16 UTC  CROP  P01 P01_c02.jpg scan_box=878,153,1336,426 size=700x417
2026-12-02 12:34:16 UTC  CROP  P02 P02_c01.jpg scan_box=858,482,934,555 size=700x672
2026-12-02 12:34:16 UTC  CROP  P04 P04_c01.jpg scan_box=629,563,972,670 size=700x218
2026-12-02 12:34:17 UTC  CROP  P07 P07_c01.jpg scan_box=1016,932,1273,1114 size=700x496
2026-12-02 12:34:17 UTC  CROP  P09 P09_c01.jpg scan_box=611,1616,1017,1900 size=700x490
2026-12-02 12:34:17 UTC  CROP  P09 P09_c02.jpg scan_box=658,1357,1096,1495 size=700x221
2026-12-02 12:34:17 UTC  CROP  P10 P10_c01.jpg scan_box=196,1917,302,2004 size=700x575
2026-12-02 12:34:17 UTC  CROP  P14 P14_c01.jpg scan_box=750,2123,1117,2261 size=700x263
2026-12-02 12:34:18 UTC  CROP  P14 P14_c02.jpg scan_box=1212,2102,1639,2247 size=700x238
2026-12-02 12:34:18 UTC  CROP  P15 P15_c01.jpg scan_box=330,2221,537,2319 size=700x331
2026-12-02 12:34:18 UTC  CROP  P16 P16_c01.jpg scan_box=867,2287,1011,2347 size=700x292
2026-12-02 12:34:18 UTC  CROP  P17 P17_c01.jpg scan_box=1193,2226,1489,2299 size=700x173
2026-12-02 12:35:48 UTC  CROP  P14 P14_c03.jpg scan_box=993,2214,1067,2250 size=700x341
2026-12-02 12:35:48 UTC  CROP  P14 P14_c04.jpg scan_box=1486,2188,1536,2219 size=700x434
2026-12-02 12:36:29 UTC  READINGS  places=11 letters=21 seen_sha256=f7f5f0f5d91fc2b31cd4d49b473d6adc9a260027460fb3dd38b78991eaa35bff
2026-12-02 12:38:40 UTC  CROP  X01 X01_c01.jpg scan_box=625,616,704,672 size=700x496 on=G01
2026-12-02 12:38:40 UTC  CROP  X02 X02_c01.jpg scan_box=1191,1196,1270,1248 size=700x461 on=G03
2026-12-02 12:40:43 UTC  APPLY  places=11 changed=10 page_sha256=6512498d002987fe034994154a119b57b24c13924002fc73a9c767f8d49cfe50 answers_sha256=2ab455033c75f90b950dc351a6a9d77743b306de854246ec3f7dd2b45ce36703 unknown_commands=0
2026-12-02 12:40:44 UTC  DONE  all conditions hold
2026-12-02 13:00:05 UTC  DONE  all conditions hold
```
