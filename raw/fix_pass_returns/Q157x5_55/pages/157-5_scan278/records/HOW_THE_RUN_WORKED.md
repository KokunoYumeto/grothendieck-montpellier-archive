# How the run worked: Q157x5_55_157-5_278

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_55_157-5_278

Page: cote 157-5, scan 278. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:15:57 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 20:16:11 UTC  CROP  P02 P02_c01.jpg scan_box=892,187,1049,293 size=700x473
2026-12-03 20:16:11 UTC  CROP  P03 P03_c01.jpg scan_box=1252,258,1387,380 size=700x633
2026-12-03 20:16:12 UTC  CROP  P07 P07_c01.jpg scan_box=1331,1010,1637,1133 size=700x281
2026-12-03 20:16:12 UTC  CROP  P10 P10_c01.jpg scan_box=616,1580,794,1706 size=700x496
2026-12-03 20:16:12 UTC  CROP  P12 P12_c01.jpg scan_box=699,1735,1061,1963 size=700x441
2026-12-03 20:16:12 UTC  CROP  P12 P12_c02.jpg scan_box=1048,1725,1402,1971 size=700x486 on=G03
2026-12-03 20:16:12 UTC  CROP  P13 P13_c01.jpg scan_box=251,2075,502,2184 size=700x304
2026-12-03 20:16:12 UTC  CROP  P13 P13_c02.jpg scan_box=711,1985,1064,2238 size=700x502
2026-12-03 20:16:12 UTC  CROP  P13 P13_c03.jpg scan_box=1036,1956,1432,2256 size=700x530 on=page.jpg
2026-12-03 20:16:12 UTC  CROP  P09 P09_c01.jpg scan_box=820,1402,1324,1531 size=700x179 on=G03
2026-12-03 20:16:29 UTC  READINGS  places=6 letters=6 seen_sha256=b79c0f1869cb329c0249a4e7f93f3bbf1b54d55f57db49ec32328f0f6d8a8f51
2026-12-03 20:16:37 UTC  CROP  P01 P01_c01.jpg scan_box=1166,55,1632,203 size=700x222
2026-12-03 20:16:37 UTC  CROP  P05 P05_c01.jpg scan_box=1172,603,1615,743 size=700x221
2026-12-03 20:16:37 UTC  CROP  P06 P06_c01.jpg scan_box=709,810,1095,967 size=700x285
2026-12-03 20:17:08 UTC  APPLY  places=6 changed=5 page_sha256=201217f68e316cf626943856589761b424b77577066162b41a4d4c8d3ab78495 answers_sha256=571f059c75bd6a376ac2210f0d53f39e37fb26ba88b7837320aca6618e1ae83d unknown_commands=0
2026-12-03 20:17:08 UTC  DONE  all conditions hold
2026-12-03 20:18:49 UTC  DONE  all conditions hold
```
