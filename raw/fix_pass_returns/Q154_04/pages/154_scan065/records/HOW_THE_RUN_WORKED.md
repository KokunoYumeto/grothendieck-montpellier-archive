# How the run worked: Q154_04_154_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_04_154_065

Page: cote 154, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: P17 (none (G02 x0.74)), P28 (none (G04 x0.58)).

## The log

```
2026-12-02 09:22:07 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=30
2026-12-02 09:24:25 UTC  CROP  P02 P02_c01.jpg scan_box=576,98,784,244 size=700x491 on=page.jpg
2026-12-02 09:24:26 UTC  CROP  P03 P03_c01.jpg scan_box=612,851,719,920 size=700x451 on=G02
2026-12-02 09:24:26 UTC  CROP  P04 P04_c01.jpg scan_box=595,895,777,956 size=700x235 on=G02
2026-12-02 09:24:26 UTC  CROP  P05 P05_c01.jpg scan_box=127,790,263,892 size=700x525 on=G02
2026-12-02 09:24:26 UTC  CROP  P06 P06_c01.jpg scan_box=264,674,361,771 size=700x700 on=G02
2026-12-02 09:24:27 UTC  CROP  P07 P07_c01.jpg scan_box=1437,114,1790,281 size=700x331 on=page.jpg
2026-12-02 09:24:27 UTC  CROP  P08 P08_c01.jpg scan_box=1446,824,1632,950 size=700x474
2026-12-02 09:24:27 UTC  CROP  P09 P09_c01.jpg scan_box=1109,840,1265,950 size=700x494
2026-12-02 09:24:27 UTC  CROP  P10 P10_c01.jpg scan_box=1164,588,1315,744 size=678x700
2026-12-02 09:24:28 UTC  CROP  P11 P11_c01.jpg scan_box=456,1060,752,1165 size=700x248 on=G03
2026-12-02 09:24:28 UTC  CROP  P14 P14_c01.jpg scan_box=156,1160,772,1259 size=700x113 on=G03
2026-12-02 09:24:28 UTC  CROP  P15 P15_c01.jpg scan_box=1644,1160,1860,1277 size=700x379 on=G03
2026-12-02 09:24:28 UTC  CROP  P21 P21_c01.jpg scan_box=1379,1524,1821,1631 size=700x169 on=G04
2026-12-02 09:24:28 UTC  CROP  P22 P22_c01.jpg scan_box=1247,1590,1745,1731 size=700x198 on=G04
2026-12-02 09:24:29 UTC  CROP  P24 P24_c01.jpg scan_box=1419,1691,1807,1809 size=700x213 on=G04
2026-12-02 09:24:29 UTC  CROP  P25 P25_c01.jpg scan_box=424,1837,755,1939 size=700x216 on=G05
2026-12-02 09:24:29 UTC  CROP  P26 P26_c01.jpg scan_box=1000,1820,1261,1921 size=700x271 on=G05
2026-12-02 09:24:29 UTC  CROP  P27 P27_c01.jpg scan_box=1449,1941,1703,2005 size=700x176 on=G05
2026-12-02 09:24:29 UTC  CROP  P29 P29_c01.jpg scan_box=1425,2006,1576,2108 size=700x473 on=G05
2026-12-02 09:24:29 UTC  CROP  P30 P30_c01.jpg scan_box=1507,2058,1902,2141 size=700x147 on=G05
2026-12-02 09:24:30 UTC  CROP  P33 P33_c01.jpg scan_box=2433,441,2824,559 size=700x211 on=G01
2026-12-02 09:24:30 UTC  CROP  P34 P34_c01.jpg scan_box=2157,656,2487,726 size=700x148 on=G01
2026-12-02 09:24:30 UTC  CROP  P35 P35_c01.jpg scan_box=2698,607,2968,795 size=700x487 on=page.jpg
2026-12-02 09:24:30 UTC  CROP  P36 P36_c01.jpg scan_box=2495,746,2870,870 size=700x231 on=G02
2026-12-02 09:24:30 UTC  CROP  P37 P37_c01.jpg scan_box=2384,1297,2556,1390 size=700x378 on=G04
2026-12-02 09:24:30 UTC  CROP  P38 P38_c01.jpg scan_box=2316,1535,2682,1653 size=700x226 on=G04
2026-12-02 09:24:31 UTC  CROP  P39 P39_c01.jpg scan_box=2114,1957,2806,2188 size=700x234 on=G05
2026-12-02 09:26:31 UTC  READINGS  places=27 letters=52 seen_sha256=5c945982abbb780643c7f546f0c6d210106df018321ca571cb69c36ef18bfaf1
2026-12-02 09:28:11 UTC  CROP  P09 P09_c02.jpg scan_box=1208,659,1299,744 size=700x654 on=G02
2026-12-02 09:28:12 UTC  CROP  X01 X01_c01.jpg scan_box=2530,314,2826,408 size=700x222 on=G01
2026-12-02 09:31:48 UTC  APPLY  places=27 changed=17 page_sha256=d02ffcfec1504b16702a5d89eb1d641eb24c308fa8a164baeb5cdb161ab01d2b answers_sha256=817f5dce6bbea34db607334384c046c5f0a25e108b5fa5131eab5f5822bd1208 unknown_commands=0
2026-12-02 09:31:48 UTC  DONE  all conditions hold
2026-12-02 09:34:10 UTC  DONE  all conditions hold
```
