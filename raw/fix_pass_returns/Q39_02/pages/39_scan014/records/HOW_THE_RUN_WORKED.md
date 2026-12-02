# How the run worked: Q39_02_39_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_02_39_014

Page: cote 39, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:44:43 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=44
2026-12-02 09:45:58 UTC  CROP  P06 P06_c01.jpg scan_box=562,291,667,366 size=700x500
2026-12-02 09:45:58 UTC  CROP  P09 P09_c01.jpg scan_box=1167,502,1274,594 size=700x602
2026-12-02 09:45:58 UTC  CROP  P14 P14_c01.jpg scan_box=465,760,847,845 size=700x156
2026-12-02 09:45:58 UTC  CROP  P15 P15_c01.jpg scan_box=786,818,980,926 size=700x390
2026-12-02 09:45:58 UTC  CROP  P16 P16_c01.jpg scan_box=1361,843,1453,912 size=700x525
2026-12-02 09:45:59 UTC  CROP  P17 P17_c01.jpg scan_box=215,954,364,1047 size=700x437
2026-12-02 09:45:59 UTC  CROP  P18 P18_c01.jpg scan_box=514,929,677,1010 size=700x348
2026-12-02 09:45:59 UTC  CROP  P20 P20_c01.jpg scan_box=246,1028,455,1097 size=700x231
2026-12-02 09:45:59 UTC  CROP  P23 P23_c01.jpg scan_box=319,1143,580,1225 size=700x220
2026-12-02 09:45:59 UTC  CROP  P24 P24_c01.jpg scan_box=421,1239,528,1310 size=700x464
2026-12-02 09:45:59 UTC  CROP  P26 P26_c01.jpg scan_box=536,1286,700,1352 size=700x282
2026-12-02 09:45:59 UTC  CROP  P27 P27_c01.jpg scan_box=935,1266,1017,1333 size=700x572
2026-12-02 09:46:00 UTC  CROP  P28 P28_c01.jpg scan_box=1301,1284,1633,1374 size=700x190
2026-12-02 09:46:00 UTC  CROP  P31 P31_c01.jpg scan_box=1341,1406,1429,1492 size=700x684
2026-12-02 09:46:00 UTC  CROP  P34 P34_c01.jpg scan_box=684,1676,799,1744 size=700x414
2026-12-02 09:46:00 UTC  CROP  P37 P37_c01.jpg scan_box=1335,1848,1472,1928 size=700x409
2026-12-02 09:46:00 UTC  CROP  P38 P38_c01.jpg scan_box=329,1949,953,2020 size=700x80
2026-12-02 09:46:00 UTC  CROP  P38 P38_c02.jpg scan_box=943,1927,1393,2000 size=700x114
2026-12-02 09:46:00 UTC  CROP  P40 P40_c01.jpg scan_box=280,2001,544,2088 size=700x231
2026-12-02 09:46:00 UTC  CROP  P43 P43_c01.jpg scan_box=560,2084,871,2163 size=700x178
2026-12-02 09:46:01 UTC  CROP  P44 P44_c01.jpg scan_box=1032,2151,1238,2231 size=700x272
2026-12-02 09:46:01 UTC  CROP  P45 P45_c01.jpg scan_box=8,1231,244,1487 size=645x700 on=page.jpg
2026-12-02 09:46:01 UTC  CROP  P45 P45_c02.jpg scan_box=4,1443,272,1627 size=700x481 on=page.jpg
2026-12-02 09:47:28 UTC  READINGS  places=21 letters=42 seen_sha256=6515cdcf9352d5d594567da2ac6414e2466dc56a1e01a4e10b96d73c918d9aac
2026-12-02 09:48:40 UTC  CROP  P40 P40_c02.jpg scan_box=479,1996,755,2080 size=700x213
2026-12-02 09:48:40 UTC  CROP  X02 X02_c01.jpg scan_box=1205,1970,1621,2069 size=700x167 on=G05
2026-12-02 09:51:50 UTC  APPLY  places=21 changed=14 page_sha256=3d8a41e74232ff5a38288dd1f918113178334d48190e90d48bee21bcef4842ad answers_sha256=9ac3f758786868e0ac5fc8ea117f9ac5a73ff94afd48738478b6229519d6a270 unknown_commands=0
2026-12-02 09:51:50 UTC  DONE  all conditions hold
2026-12-02 10:07:26 UTC  DONE  all conditions hold
```
