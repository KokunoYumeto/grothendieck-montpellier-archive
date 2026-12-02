# How the run worked: Q80_06_80_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_06_80_037

Page: cote 80, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:07 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=24
2026-12-02 11:36:10 UTC  CROP  P01 P01_c01.jpg scan_box=788,178,1202,255 size=700x130
2026-12-02 11:36:11 UTC  CROP  P04 P04_c01.jpg scan_box=1105,256,1319,349 size=700x304
2026-12-02 11:36:11 UTC  CROP  P05 P05_c01.jpg scan_box=1229,379,1318,443 size=700x503
2026-12-02 11:36:11 UTC  CROP  P07 P07_c01.jpg scan_box=866,484,1118,595 size=700x308
2026-12-02 11:36:11 UTC  CROP  P09 P09_c01.jpg scan_box=282,642,408,720 size=700x433
2026-12-02 11:36:12 UTC  CROP  P10 P10_c01.jpg scan_box=536,560,836,696 size=700x317
2026-12-02 11:36:12 UTC  CROP  P11 P11_c01.jpg scan_box=961,546,1087,669 size=700x683
2026-12-02 11:36:12 UTC  CROP  P12 P12_c01.jpg scan_box=1334,551,1639,674 size=700x282
2026-12-02 11:36:12 UTC  CROP  P13 P13_c01.jpg scan_box=422,768,1135,896 size=700x126
2026-12-02 11:36:12 UTC  CROP  P15 P15_c01.jpg scan_box=291,981,517,1073 size=700x285
2026-12-02 11:36:13 UTC  CROP  P16 P16_c01.jpg scan_box=1546,916,1675,1030 size=700x619
2026-12-02 11:36:13 UTC  CROP  P17 P17_c01.jpg scan_box=577,1253,738,1311 size=700x252
2026-12-02 11:36:13 UTC  CROP  P21 P21_c01.jpg scan_box=829,1525,968,1625 size=700x504
2026-12-02 11:36:13 UTC  CROP  P22 P22_c01.jpg scan_box=727,1646,1086,1795 size=700x291
2026-12-02 11:36:13 UTC  CROP  P22 P22_c02.jpg scan_box=833,1801,1041,1942 size=700x475
2026-12-02 11:36:14 UTC  CROP  P23 P23_c01.jpg scan_box=441,2070,688,2208 size=700x391
2026-12-02 11:36:14 UTC  CROP  P23 P23_c02.jpg scan_box=1393,2039,1671,2228 size=700x476
2026-12-02 11:36:14 UTC  CROP  P24 P24_c01.jpg scan_box=650,2222,770,2301 size=700x461
2026-12-02 11:37:18 UTC  READINGS  places=17 letters=34 seen_sha256=99e2b0ccee528250e8d3e235dd98ad002b268eed1fb07e78e78aca7d1ebeded8
2026-12-02 11:38:39 UTC  CROP  X01 X01_c01.jpg scan_box=594,55,870,164 size=700x276 on=page.jpg
2026-12-02 11:39:53 UTC  APPLY  places=17 changed=5 page_sha256=034d0444f9d13f43482543306d16b1f2bd344919a7bf9d5d0ccddb3cd2a72ed4 answers_sha256=c4b0e2bd8f330da89f27aa9e7e273f06860abe21d9c6b2692a283584f2fb5ccc unknown_commands=0
2026-12-02 11:39:53 UTC  DONE  all conditions hold
2026-12-02 12:20:07 UTC  DONE  all conditions hold
```
