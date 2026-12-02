# How the run worked: Q91_03_91_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_03_91_018

Page: cote 91, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:11 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=28
2026-12-02 12:18:34 UTC  CROP  P01 P01_c01.jpg scan_box=572,31,1096,134 size=700x138
2026-12-02 12:18:35 UTC  CROP  P02 P02_c01.jpg scan_box=1450,49,1626,135 size=700x342
2026-12-02 12:18:35 UTC  CROP  P03 P03_c01.jpg scan_box=349,118,661,223 size=700x236
2026-12-02 12:18:35 UTC  CROP  P04 P04_c01.jpg scan_box=881,241,1157,316 size=700x190
2026-12-02 12:18:35 UTC  CROP  P05 P05_c01.jpg scan_box=1047,338,1281,408 size=700x209
2026-12-02 12:18:35 UTC  CROP  P06 P06_c01.jpg scan_box=1152,492,1412,589 size=700x261
2026-12-02 12:18:35 UTC  CROP  P10 P10_c01.jpg scan_box=1078,772,1473,876 size=700x184
2026-12-02 12:18:35 UTC  CROP  P14 P14_c01.jpg scan_box=691,1083,789,1155 size=700x514
2026-12-02 12:18:36 UTC  CROP  P23 P23_c01.jpg scan_box=611,1373,1181,1446 size=700x90
2026-12-02 12:18:36 UTC  CROP  P23 P23_c02.jpg scan_box=584,1502,1125,1590 size=700x114
2026-12-02 12:18:36 UTC  CROP  P24 P24_c01.jpg scan_box=288,1475,364,1545 size=700x645
2026-12-02 12:18:36 UTC  CROP  P25 P25_c01.jpg scan_box=307,1607,773,1704 size=700x146
2026-12-02 12:18:36 UTC  CROP  P26 P26_c01.jpg scan_box=733,1695,908,1777 size=700x328
2026-12-02 12:18:36 UTC  CROP  P26 P26_c02.jpg scan_box=944,1858,1412,1955 size=700x145
2026-12-02 12:18:37 UTC  CROP  P27 P27_c01.jpg scan_box=297,1797,381,1874 size=700x642
2026-12-02 12:18:37 UTC  CROP  P28 P28_c01.jpg scan_box=804,1991,948,2078 size=700x423
2026-12-02 12:18:37 UTC  CROP  P29 P29_c01.jpg scan_box=1104,1993,1286,2076 size=700x319
2026-12-02 12:18:37 UTC  CROP  P30 P30_c01.jpg scan_box=34,373,292,777 size=447x700 on=page.jpg
2026-12-02 12:18:37 UTC  CROP  P31 P31_c01.jpg scan_box=26,2053,112,2150 size=621x700 on=page.jpg
2026-12-02 12:19:58 UTC  READINGS  places=18 letters=34 seen_sha256=b8cd5ceb4ae2ab73e344be11417f7e73767157f662ee221224cd3d621483e2f8
2026-12-02 12:21:41 UTC  CROP  P22 P22_c01.jpg scan_box=172,1003,251,1264 size=212x700 on=G02
2026-12-02 12:21:41 UTC  CROP  X01 X01_c01.jpg scan_box=270,346,731,438 size=700x140 on=G01
2026-12-02 12:21:42 UTC  CROP  X02 X02_c01.jpg scan_box=1168,1142,1457,1246 size=700x252 on=G03
2026-12-02 12:23:31 UTC  APPLY  places=18 changed=11 page_sha256=3e071c89463d0991eb97fc680f6168082f1796af65ca81087f8fac4a3520b401 answers_sha256=54c56a0ac4975acb2f3c677adeed94bcb172d5ead01c3d5bf37118da5028b06c unknown_commands=0
2026-12-02 12:23:31 UTC  DONE  all conditions hold
2026-12-02 12:46:00 UTC  DONE  all conditions hold
```
