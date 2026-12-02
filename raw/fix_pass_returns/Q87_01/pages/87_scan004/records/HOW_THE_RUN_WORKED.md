# How the run worked: Q87_01_87_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_01_87_004

Page: cote 87, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:33 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=24
2026-12-02 12:27:20 UTC  CROP  P01 P01_c01.jpg scan_box=212,64,301,141 size=700x606 on=page.jpg
2026-12-02 12:27:20 UTC  CROP  P03 P03_c01.jpg scan_box=355,157,518,247 size=700x387
2026-12-02 12:27:20 UTC  CROP  P03 P03_c02.jpg scan_box=1396,184,1617,295 size=700x352
2026-12-02 12:27:21 UTC  CROP  P04 P04_c01.jpg scan_box=1429,363,1680,470 size=700x298
2026-12-02 12:27:21 UTC  CROP  P05 P05_c01.jpg scan_box=366,484,582,541 size=700x185
2026-12-02 12:27:21 UTC  CROP  P06 P06_c01.jpg scan_box=643,437,725,496 size=700x504
2026-12-02 12:27:21 UTC  CROP  P07 P07_c01.jpg scan_box=714,459,837,551 size=700x524
2026-12-02 12:27:22 UTC  CROP  P08 P08_c01.jpg scan_box=834,457,972,545 size=700x446
2026-12-02 12:27:22 UTC  CROP  P09 P09_c01.jpg scan_box=313,550,404,625 size=700x577
2026-12-02 12:27:22 UTC  CROP  P10 P10_c01.jpg scan_box=550,551,773,625 size=700x232
2026-12-02 12:27:22 UTC  CROP  P13 P13_c01.jpg scan_box=719,612,1153,685 size=700x118
2026-12-02 12:27:22 UTC  CROP  P13 P13_c02.jpg scan_box=1203,604,1639,709 size=700x169
2026-12-02 12:27:23 UTC  CROP  P15 P15_c01.jpg scan_box=881,857,1033,931 size=700x341
2026-12-02 12:27:23 UTC  CROP  P17 P17_c01.jpg scan_box=936,965,1286,1030 size=700x130
2026-12-02 12:27:23 UTC  CROP  P20 P20_c01.jpg scan_box=549,1204,932,1297 size=700x170
2026-12-02 12:27:23 UTC  CROP  P20 P20_c02.jpg scan_box=1224,1186,1665,1319 size=700x211
2026-12-02 12:27:24 UTC  CROP  P22 P22_c01.jpg scan_box=562,1419,833,1497 size=700x201
2026-12-02 12:27:24 UTC  CROP  P22 P22_c02.jpg scan_box=1014,1510,1438,1613 size=700x170
2026-12-02 12:27:24 UTC  CROP  P22 P22_c03.jpg scan_box=568,1732,848,1920 size=700x470
2026-12-02 12:27:24 UTC  CROP  P23 P23_c01.jpg scan_box=423,2088,680,2206 size=700x321
2026-12-02 12:27:25 UTC  CROP  P24 P24_c01.jpg scan_box=688,2099,930,2207 size=700x312
2026-12-02 12:27:25 UTC  CROP  P24 P24_c02.jpg scan_box=1160,2111,1658,2308 size=700x277
2026-12-02 12:28:37 UTC  READINGS  places=16 letters=31 seen_sha256=60f79f027c9d5b37d48ec5d67fd7a38718f2b07ec52ef0439cddf561203eb993
2026-12-02 12:30:59 UTC  APPLY  places=16 changed=5 page_sha256=1668865718dea3653ac9d8ed5d741b8317a4db106a0defbe357f315b1254ab09 answers_sha256=0db251ecfaa1d9889066feac2cd609dff518945fa018f8c78e55a64cd4d86f20 unknown_commands=0
2026-12-02 12:30:59 UTC  DONE  all conditions hold
2026-12-02 12:55:46 UTC  DONE  all conditions hold
```
