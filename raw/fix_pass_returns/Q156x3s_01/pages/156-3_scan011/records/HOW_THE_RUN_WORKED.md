# How the run worked: Q156x3s_01_156-3_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_01_156-3_011

Page: cote 156-3, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:23:22 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 16:24:17 UTC  CROP  P02 P02_c01.jpg scan_box=705,161,1126,265 size=700x173
2026-12-02 16:24:18 UTC  CROP  P04 P04_c01.jpg scan_box=1328,400,1482,469 size=700x314
2026-12-02 16:24:18 UTC  CROP  P05 P05_c01.jpg scan_box=1494,330,1678,506 size=700x670 on=page.jpg
2026-12-02 16:24:18 UTC  CROP  P06 P06_c01.jpg scan_box=449,524,530,601 size=700x665
2026-12-02 16:24:18 UTC  CROP  P07 P07_c01.jpg scan_box=699,798,932,910 size=700x336
2026-12-02 16:24:18 UTC  CROP  P07 P07_c02.jpg scan_box=1144,797,1401,910 size=700x308
2026-12-02 16:24:18 UTC  CROP  P08 P08_c01.jpg scan_box=281,979,838,1165 size=700x234
2026-12-02 16:24:18 UTC  CROP  P09 P09_c01.jpg scan_box=244,1460,396,1570 size=700x507
2026-12-02 16:24:19 UTC  CROP  P10 P10_c01.jpg scan_box=412,1405,540,1526 size=700x662
2026-12-02 16:24:19 UTC  CROP  P11 P11_c01.jpg scan_box=471,1477,542,1533 size=700x552
2026-12-02 16:24:19 UTC  CROP  P12 P12_c01.jpg scan_box=1213,1407,1386,1504 size=700x392
2026-12-02 16:24:19 UTC  CROP  P13 P13_c01.jpg scan_box=1375,1364,1518,1485 size=700x592
2026-12-02 16:24:19 UTC  CROP  P14 P14_c01.jpg scan_box=1420,1417,1502,1481 size=700x546
2026-12-02 16:24:19 UTC  CROP  P15 P15_c01.jpg scan_box=1039,1538,1211,1608 size=700x285
2026-12-02 16:24:20 UTC  CROP  P16 P16_c01.jpg scan_box=331,1669,590,1867 size=700x535
2026-12-02 16:24:20 UTC  CROP  P17 P17_c01.jpg scan_box=644,2062,889,2128 size=700x189
2026-12-02 16:24:20 UTC  CROP  P18 P18_c01.jpg scan_box=868,2265,1096,2346 size=700x249
2026-12-02 16:24:20 UTC  CROP  X01 X01_c01.jpg scan_box=246,1309,1115,1433 size=700x100 on=G02
2026-12-02 16:25:07 UTC  CROP  X01 X01_c02.jpg scan_box=678,1318,1062,1406 size=700x160 on=G02
2026-12-02 16:26:12 UTC  READINGS  places=16 letters=24 seen_sha256=cfc27aadc53ab16057f2210c3f0cb0a754b9ca01518ace438975f7572266b6d9
2026-12-02 16:31:01 UTC  APPLY  places=16 changed=6 page_sha256=259483a2ce800a902c26dc66432fefa949fc574cd6543150efdbf37a5e7d665d answers_sha256=e0a0e91adca9f8f60b120c0a79e9654814cc58718e08fb1df5161d245de17164 unknown_commands=0
2026-12-02 16:31:01 UTC  DONE  all conditions hold
2026-12-02 16:31:51 UTC  DONE  all conditions hold
```
