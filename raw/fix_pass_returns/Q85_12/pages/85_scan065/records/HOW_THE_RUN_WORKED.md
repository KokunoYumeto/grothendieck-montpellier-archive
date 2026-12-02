# How the run worked: Q85_12_85_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_12_85_065

Page: cote 85, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:54 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-02 11:46:14 UTC  CROP  P01 P01_c01.jpg scan_box=271,492,1070,753 size=700x229
2026-12-02 11:46:14 UTC  CROP  P01 P01_c02.jpg scan_box=1250,463,1676,862 size=700x656
2026-12-02 11:46:14 UTC  CROP  P02 P02_c01.jpg scan_box=255,841,508,1008 size=700x462 on=G01
2026-12-02 11:46:14 UTC  CROP  P03 P03_c01.jpg scan_box=289,1135,374,1203 size=700x560
2026-12-02 11:46:15 UTC  CROP  P06 P06_c01.jpg scan_box=378,1321,758,1406 size=700x157
2026-12-02 11:46:15 UTC  CROP  P07 P07_c01.jpg scan_box=525,1384,613,1461 size=700x612
2026-12-02 11:46:15 UTC  CROP  P09 P09_c01.jpg scan_box=214,1465,455,1535 size=700x203
2026-12-02 11:46:15 UTC  CROP  P11 P11_c01.jpg scan_box=696,1439,856,1508 size=700x302
2026-12-02 11:46:15 UTC  CROP  P14 P14_c01.jpg scan_box=713,1508,1073,1561 size=700x103
2026-12-02 11:46:15 UTC  CROP  P17 P17_c01.jpg scan_box=1017,1556,1145,1619 size=700x345
2026-12-02 11:46:16 UTC  CROP  P18 P18_c01.jpg scan_box=1023,2135,1524,2307 size=700x240 on=G05
2026-12-02 11:46:16 UTC  CROP  P19 P19_c01.jpg scan_box=1254,1827,1516,2083 size=700x684
2026-12-02 11:46:16 UTC  CROP  P19 P19_c02.jpg scan_box=841,1810,1224,2075 size=700x484
2026-12-02 11:46:16 UTC  CROP  P20 P20_c01.jpg scan_box=455,2071,528,2150 size=647x700
2026-12-02 11:46:16 UTC  CROP  P21 P21_c01.jpg scan_box=377,2070,454,2151 size=665x700
2026-12-02 11:46:16 UTC  CROP  P22 P22_c01.jpg scan_box=451,1986,525,2070 size=617x700
2026-12-02 11:46:17 UTC  CROP  P23 P23_c01.jpg scan_box=664,1629,1530,1768 size=700x112 on=G04
2026-12-02 11:46:17 UTC  CROP  P23 P23_c02.jpg scan_box=169,1645,362,1750 size=700x381 on=G04
2026-12-02 11:48:18 UTC  READINGS  places=15 letters=30 seen_sha256=37dc2860cf65d5ad0bed2b9835c6fe1976b39fc716b67a04a7c5644f0b0d4250
2026-12-02 11:52:21 UTC  APPLY  places=15 changed=8 page_sha256=3194ddfd917a394f79affb5521ae2bf1d1c91d6f39468b753d7299447e6def75 answers_sha256=8eeb04c15ba27947f4eb4ed9c66e3f2af372e39d7091440498fdac9f9f8db76d unknown_commands=0
2026-12-02 11:52:21 UTC  DONE  all conditions hold
2026-12-02 12:08:20 UTC  DONE  all conditions hold
```
