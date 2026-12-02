# How the run worked: Q98_02_98_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_02_98_014

Page: cote 98, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:26 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-02 09:13:56 UTC  CROP  P01 P01_c01.jpg scan_box=1138,94,1234,181 size=700x634
2026-12-02 09:13:56 UTC  CROP  P02 P02_c01.jpg scan_box=685,156,884,242 size=700x303
2026-12-02 09:13:57 UTC  CROP  P03 P03_c01.jpg scan_box=1410,213,1557,288 size=700x357
2026-12-02 09:13:58 UTC  CROP  P04 P04_c01.jpg scan_box=932,291,1330,407 size=700x204
2026-12-02 09:13:59 UTC  CROP  P06 P06_c01.jpg scan_box=1315,356,1572,465 size=700x297
2026-12-02 09:13:59 UTC  CROP  P07 P07_c01.jpg scan_box=329,501,523,613 size=700x404 on=G02
2026-12-02 09:14:00 UTC  CROP  P08 P08_c01.jpg scan_box=527,491,901,599 size=700x202
2026-12-02 09:14:00 UTC  CROP  P10 P10_c01.jpg scan_box=829,823,948,909 size=700x506
2026-12-02 09:14:01 UTC  CROP  P14 P14_c01.jpg scan_box=1002,1158,1249,1259 size=700x286
2026-12-02 09:14:02 UTC  CROP  P15 P15_c01.jpg scan_box=527,1259,985,1391 size=700x202
2026-12-02 09:14:02 UTC  CROP  P15 P15_c02.jpg scan_box=1063,1261,1312,1356 size=700x267
2026-12-02 09:14:03 UTC  CROP  P19 P19_c01.jpg scan_box=1319,1490,1560,1600 size=700x320
2026-12-02 09:14:04 UTC  CROP  P20 P20_c01.jpg scan_box=337,1857,675,1943 size=700x178
2026-12-02 09:14:04 UTC  CROP  P21 P21_c01.jpg scan_box=345,1950,663,2026 size=700x167
2026-12-02 09:14:05 UTC  CROP  P22 P22_c01.jpg scan_box=1142,1920,1673,2010 size=700x119
2026-12-02 09:14:06 UTC  CROP  P23 P23_c01.jpg scan_box=985,2001,1347,2092 size=700x176
2026-12-02 09:14:06 UTC  CROP  P24 P24_c01.jpg scan_box=1330,2066,1663,2133 size=700x141
2026-12-02 09:14:07 UTC  CROP  P25 P25_c01.jpg scan_box=72,1587,329,1791 size=700x556 on=page.jpg
2026-12-02 09:15:36 UTC  READINGS  places=18 letters=33 seen_sha256=532771221a9daabbd091213e57c78642f869011b2bc4015d4c3947ee0621b84a
2026-12-02 09:17:08 UTC  CROP  P24 P24_c02.jpg scan_box=1272,2006,1646,2134 size=700x240 on=G04
2026-12-02 09:17:08 UTC  CROP  X01 X01_c01.jpg scan_box=306,1042,639,1130 size=700x185 on=G02
2026-12-02 09:20:19 UTC  APPLY  places=18 changed=12 page_sha256=dc9bd0261c7b81626adcfdf5a455491d835d3719dc805cf3e3bcd9894a63d2d4 answers_sha256=22552c77a3edfd6794bd2aa78b1fcfb50cdb8f330bdcdf68b1c63e6e800edb5d unknown_commands=0
2026-12-02 09:20:19 UTC  DONE  all conditions hold
2026-12-02 09:39:34 UTC  DONE  all conditions hold
```
