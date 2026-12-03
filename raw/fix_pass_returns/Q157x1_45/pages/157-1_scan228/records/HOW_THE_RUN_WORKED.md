# How the run worked: Q157x1_45_157-1_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_45_157-1_228

Page: cote 157-1, scan 228. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:10 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=11
2026-12-03 15:34:12 UTC  CROP  P01 P01_c01.jpg scan_box=248,264,361,340 size=700x471
2026-12-03 15:34:12 UTC  CROP  P02 P02_c01.jpg scan_box=242,448,350,536 size=700x570
2026-12-03 15:34:12 UTC  CROP  P03 P03_c01.jpg scan_box=670,413,818,488 size=700x355
2026-12-03 15:34:12 UTC  CROP  P04 P04_c01.jpg scan_box=620,1326,712,1439 size=570x700
2026-12-03 15:34:13 UTC  CROP  P05 P05_c01.jpg scan_box=1215,1496,1312,1585 size=700x642
2026-12-03 15:34:13 UTC  CROP  P06 P06_c01.jpg scan_box=380,1830,486,1948 size=629x700
2026-12-03 15:34:13 UTC  CROP  P07 P07_c01.jpg scan_box=273,1936,406,2038 size=700x537
2026-12-03 15:34:14 UTC  CROP  P08 P08_c01.jpg scan_box=987,1989,1098,2150 size=483x700
2026-12-03 15:34:14 UTC  CROP  P08 P08_c02.jpg scan_box=1315,2001,1573,2132 size=700x355
2026-12-03 15:34:14 UTC  CROP  P09 P09_c01.jpg scan_box=957,2118,1348,2217 size=700x177 on=G04
2026-12-03 15:34:14 UTC  CROP  P10 P10_c01.jpg scan_box=1095,2194,1251,2292 size=700x440 on=G04
2026-12-03 15:34:15 UTC  CROP  P11 P11_c01.jpg scan_box=892,2212,1533,2339 size=700x139
2026-12-03 15:36:01 UTC  READINGS  places=11 letters=11 seen_sha256=f85fa584dd3e5c58740b339354c28aae9f2312c070c29d4fad6541d9fc244080
2026-12-03 15:37:42 UTC  CROP  P08 P08_c03.jpg scan_box=940,1926,1057,1996 size=700x419
2026-12-03 15:38:24 UTC  APPLY  places=11 changed=9 page_sha256=9aa060181be6f6ed58618673ab0cb078cdd8a92d2ca058078c336fea885e0b6b answers_sha256=6b97f6e280d76100a85b02b87c70dff7e93b11b4416c18353b66d7e2e5c0c001 unknown_commands=0
2026-12-03 15:38:24 UTC  DONE  all conditions hold
2026-12-03 16:04:12 UTC  DONE  all conditions hold
```
