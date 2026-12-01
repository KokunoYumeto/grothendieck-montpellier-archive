# How the run worked: FIXA97_78_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_077

Page: cote 78, scan 77. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:51 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=5
2026-12-01 15:16:15 UTC  CROP  P02 P02_c01.jpg scan_box=668,154,835,252 size=700x411
2026-12-01 15:16:18 UTC  CROP  P10 P10_c01.jpg scan_box=269,1787,342,1848 size=700x585
2026-12-01 15:16:21 UTC  CROP  P11 P11_c01.jpg scan_box=735,1877,909,1969 size=700x370
2026-12-01 15:16:23 UTC  CROP  P14 P14_c01.jpg scan_box=774,2069,972,2164 size=700x336
2026-12-01 15:16:24 UTC  CROP  P14 P14_c02.jpg scan_box=1052,2028,1228,2163 size=700x537
2026-12-01 15:16:28 UTC  CROP  P14 P14_c03.jpg scan_box=1211,2057,1580,2163 size=700x201
2026-12-01 15:16:30 UTC  CROP  P15 P15_c01.jpg scan_box=491,2202,789,2324 size=700x287
2026-12-01 15:16:33 UTC  CROP  P15 P15_c02.jpg scan_box=785,2200,1142,2325 size=700x245
2026-12-01 15:16:53 UTC  READINGS  places=5 letters=8 seen_sha256=9b1f022e4d67351f9ca09fe8c91c5d2d92437cae78a7d0a1007762450e9d7519
2026-12-01 15:17:17 UTC  CROP  P14 P14_c04.jpg scan_box=1094,2036,1208,2102 size=700x405
2026-12-01 15:17:18 UTC  CROP  P14 P14_c05.jpg scan_box=753,2067,847,2147 size=700x596
2026-12-01 15:17:19 UTC  CROP  P14 P14_c06.jpg scan_box=1328,2059,1550,2150 size=700x287
2026-12-01 15:17:57 UTC  APPLY  places=5 changed=2 page_sha256=af08037d4acce9b4d8441a4d5d5ae78b72a837a6b9a30cff2f0ec342b860d61f answers_sha256=551c8b3c033a057a55f6c994ae1af0487fdafe4dd418d266298159990f0ba69d unknown_commands=0
2026-12-01 15:17:59 UTC  DONE  all conditions hold
2026-12-01 15:43:49 UTC  DONE  all conditions hold
```
