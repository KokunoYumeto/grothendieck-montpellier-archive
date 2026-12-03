# How the run worked: Q157x5a_04_157-5_548

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_04_157-5_548

Page: cote 157-5, scan 548. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:42:42 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=22
2026-12-03 18:43:45 UTC  CROP  P01 P01_c01.jpg scan_box=243,108,350,201 size=700x608
2026-12-03 18:43:45 UTC  CROP  P03 P03_c01.jpg scan_box=940,100,1007,168 size=690x700
2026-12-03 18:43:45 UTC  CROP  P06 P06_c01.jpg scan_box=463,653,804,780 size=700x261
2026-12-03 18:43:45 UTC  CROP  P06 P06_c02.jpg scan_box=1179,578,1605,760 size=700x299
2026-12-03 18:43:45 UTC  CROP  P07 P07_c01.jpg scan_box=475,935,586,1035 size=700x631
2026-12-03 18:43:45 UTC  CROP  P08 P08_c01.jpg scan_box=576,1004,860,1089 size=700x210
2026-12-03 18:43:46 UTC  CROP  P08 P08_c02.jpg scan_box=848,988,1078,1148 size=700x487
2026-12-03 18:43:46 UTC  CROP  P12 P12_c01.jpg scan_box=1232,1588,1363,1701 size=700x604
2026-12-03 18:43:46 UTC  CROP  P16 P16_c01.jpg scan_box=611,1878,724,1933 size=700x341
2026-12-03 18:43:46 UTC  CROP  P18 P18_c01.jpg scan_box=850,1917,1258,2008 size=700x156
2026-12-03 18:43:46 UTC  CROP  P21 P21_c01.jpg scan_box=903,2194,1034,2274 size=700x427
2026-12-03 18:43:47 UTC  CROP  P23 P23_c01.jpg scan_box=1230,268,1675,547 size=700x439 on=G01
2026-12-03 18:45:51 UTC  READINGS  places=10 letters=10 seen_sha256=059404697f8e38239ba7651c601d3c2b7e14ade53bf7046b2b0232d81ac88101
2026-12-03 18:48:09 UTC  CROP  P02 P02_c01.jpg scan_box=501,71,800,170 size=700x232 on=G01
2026-12-03 18:48:09 UTC  CROP  P09 P09_c01.jpg scan_box=1106,1264,1194,1352 size=700x700 on=G03
2026-12-03 18:49:19 UTC  APPLY  places=10 changed=9 page_sha256=70fee3cfdd3d2c6d166fc2ef002aa03bd7f047a8163217e316b203f4caa34720 answers_sha256=ff19dd935218e0bb0abfe5d88bced7fedc13d1c65ba0715240a3cb14fb54ad8d unknown_commands=0
2026-12-03 18:49:19 UTC  DONE  all conditions hold
```
