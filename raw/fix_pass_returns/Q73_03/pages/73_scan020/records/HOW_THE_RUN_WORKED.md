# How the run worked: Q73_03_73_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_03_73_020

Page: cote 73, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:29 UTC.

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
| a letter | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: X01 (none (G01 x0.94)).

## The log

```
2026-12-02 12:42:50 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=12
2026-12-02 12:44:17 UTC  CROP  P01 P01_c01.jpg scan_box=217,83,275,134 size=700x616
2026-12-02 12:44:17 UTC  CROP  P02 P02_c01.jpg scan_box=428,292,670,373 size=700x234
2026-12-02 12:44:17 UTC  CROP  P03 P03_c01.jpg scan_box=1242,240,1438,357 size=700x418
2026-12-02 12:44:17 UTC  CROP  P04 P04_c01.jpg scan_box=295,574,659,663 size=700x171
2026-12-02 12:44:18 UTC  CROP  P05 P05_c01.jpg scan_box=610,1024,777,1150 size=700x528 on=G04
2026-12-02 12:44:18 UTC  CROP  P05 P05_c02.jpg scan_box=1460,1038,1655,1137 size=700x355 on=G04
2026-12-02 12:44:18 UTC  CROP  P06 P06_c01.jpg scan_box=1363,1365,1648,1461 size=700x236
2026-12-02 12:44:18 UTC  CROP  P07 P07_c01.jpg scan_box=579,1482,911,1594 size=700x236 on=G05
2026-12-02 12:44:18 UTC  CROP  P08 P08_c01.jpg scan_box=1110,1631,1463,1750 size=700x236
2026-12-02 12:44:19 UTC  CROP  P09 P09_c01.jpg scan_box=887,1878,1368,2006 size=700x186
2026-12-02 12:44:19 UTC  CROP  P10 P10_c01.jpg scan_box=420,1971,844,2083 size=700x185
2026-12-02 12:44:19 UTC  CROP  P10 P10_c02.jpg scan_box=611,2155,1129,2238 size=700x112
2026-12-02 12:44:19 UTC  CROP  P11 P11_c01.jpg scan_box=65,2214,219,2287 size=700x332
2026-12-02 12:45:17 UTC  CROP  P06 P06_c02.jpg scan_box=426,1229,617,1381 size=700x557
2026-12-02 12:45:17 UTC  CROP  P08 P08_c02.jpg scan_box=455,1618,919,1729 size=700x167
2026-12-02 12:45:18 UTC  CROP  P09 P09_c02.jpg scan_box=420,1846,881,1963 size=700x178
2026-12-02 12:45:18 UTC  CROP  P10 P10_c03.jpg scan_box=196,1961,430,2089 size=700x383
2026-12-02 12:46:08 UTC  READINGS  places=11 letters=22 seen_sha256=5742b6b7158575c65e366536356246e2677b47d2dc5dc6690dc7b0006eaba3de
2026-12-02 12:49:57 UTC  APPLY  places=11 changed=5 page_sha256=86592ed7d38d12c6a17e9cf05e20a24dfa0c0351335745ab72cf81346d63c59a answers_sha256=c7c4cf1bebbb86f494d907e9a3db31df732225bd956c29b8e8d6e44160d47822 unknown_commands=0
2026-12-02 12:49:57 UTC  DONE  all conditions hold
2026-12-02 12:51:29 UTC  DONE  all conditions hold
```
