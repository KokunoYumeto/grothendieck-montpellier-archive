# How the run worked: Q142s_04_142_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_04_142_028

Page: cote 142, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:36 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=27
2026-12-02 15:45:29 UTC  CROP  P01 P01_c01.jpg scan_box=937,20,1273,159 size=700x290
2026-12-02 15:45:29 UTC  CROP  P03 P03_c01.jpg scan_box=476,153,891,254 size=700x170
2026-12-02 15:45:29 UTC  CROP  P04 P04_c01.jpg scan_box=1165,241,1237,286 size=700x437
2026-12-02 15:45:30 UTC  CROP  P10 P10_c01.jpg scan_box=843,844,962,915 size=700x418
2026-12-02 15:45:30 UTC  CROP  P11 P11_c01.jpg scan_box=756,912,912,996 size=700x377
2026-12-02 15:45:30 UTC  CROP  P13 P13_c01.jpg scan_box=1374,886,1625,972 size=700x240
2026-12-02 15:45:30 UTC  CROP  P18 P18_c01.jpg scan_box=136,1205,206,1283 size=628x700
2026-12-02 15:45:30 UTC  CROP  P24 P24_c01.jpg scan_box=623,1226,1307,1340 size=700x117
2026-12-02 15:45:30 UTC  CROP  P25 P25_c01.jpg scan_box=841,1336,1058,1415 size=700x255
2026-12-02 15:45:30 UTC  CROP  P29 P29_c01.jpg scan_box=1322,1479,1615,1582 size=700x246
2026-12-02 15:45:31 UTC  CROP  P30 P30_c01.jpg scan_box=529,1593,953,1663 size=700x116
2026-12-02 15:45:31 UTC  CROP  P31 P31_c01.jpg scan_box=456,1721,1069,1843 size=700x139
2026-12-02 15:45:31 UTC  CROP  P32 P32_c01.jpg scan_box=270,1825,591,1996 size=700x373
2026-12-02 15:45:31 UTC  CROP  P34 P34_c01.jpg scan_box=745,1856,1052,1937 size=700x185
2026-12-02 15:45:31 UTC  CROP  P39 P39_c01.jpg scan_box=1302,1640,1421,1717 size=700x453
2026-12-02 15:45:32 UTC  CROP  P46 P46_c01.jpg scan_box=20,1848,247,2267 size=379x700
2026-12-02 15:46:05 UTC  CROP  P18 P18_c02.jpg scan_box=362,1214,450,1282 size=700x541
2026-12-02 15:46:05 UTC  CROP  P34 P34_c02.jpg scan_box=755,1850,962,1928 size=700x264
2026-12-02 15:46:05 UTC  CROP  P46 P46_c02.jpg scan_box=20,2114,325,2334 size=700x505
2026-12-02 15:46:06 UTC  CROP  P03 P03_c02.jpg scan_box=668,150,773,243 size=700x620
2026-12-02 15:47:22 UTC  READINGS  places=17 letters=19 seen_sha256=34ed5db024223eced221cffd16ce84803e48d60927b865a3dee560e65a9819dd
2026-12-02 15:48:05 UTC  CROP  X01 X01_c01.jpg scan_box=370,1103,451,1283 size=315x700 on=G03
2026-12-02 15:50:07 UTC  APPLY  places=17 changed=8 page_sha256=1e51a046a6a33cf06618ba93c2292db94e66433f90c3d6ceb973dd02e347a671 answers_sha256=c074c2d955f6d462a53e68a3c2a6cc5c1b05541a2b8e7ab2fa4318311114e822 unknown_commands=0
2026-12-02 15:50:08 UTC  DONE  all conditions hold
```
