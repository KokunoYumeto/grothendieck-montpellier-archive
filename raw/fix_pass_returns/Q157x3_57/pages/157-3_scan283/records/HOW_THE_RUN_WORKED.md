# How the run worked: Q157x3_57_157-3_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_57_157-3_283

Page: cote 157-3, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:52 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-03 20:41:00 UTC  CROP  P01 P01_c01.jpg scan_box=830,89,1118,165 size=700x185
2026-12-03 20:41:00 UTC  CROP  P03 P03_c01.jpg scan_box=918,186,1168,262 size=700x213
2026-12-03 20:41:00 UTC  CROP  P07 P07_c01.jpg scan_box=236,1225,444,1319 size=700x316
2026-12-03 20:41:00 UTC  CROP  P08 P08_c01.jpg scan_box=353,1477,716,1588 size=700x214
2026-12-03 20:41:00 UTC  CROP  P09 P09_c01.jpg scan_box=1110,1473,1459,1592 size=700x239
2026-12-03 20:41:00 UTC  CROP  P11 P11_c01.jpg scan_box=1374,1940,1590,2025 size=700x275
2026-12-03 20:41:00 UTC  CROP  P13 P13_c01.jpg scan_box=1026,2088,1213,2171 size=700x311
2026-12-03 20:41:00 UTC  CROP  P14 P14_c01.jpg scan_box=1432,2044,1635,2133 size=700x307
2026-12-03 20:41:00 UTC  CROP  P15 P15_c01.jpg scan_box=963,2143,1198,2220 size=700x229
2026-12-03 20:41:00 UTC  CROP  P15 P15_c02.jpg scan_box=1182,2123,1341,2205 size=700x361
2026-12-03 20:41:00 UTC  CROP  P16 P16_c01.jpg scan_box=899,2199,1105,2271 size=700x245
2026-12-03 20:41:00 UTC  CROP  P16 P16_c02.jpg scan_box=882,2202,1480,2280 size=700x91
2026-12-03 20:41:01 UTC  CROP  P10 P10_c01.jpg scan_box=913,1960,1214,2126 size=700x386
2026-12-03 20:41:14 UTC  READINGS  places=10 letters=10 seen_sha256=7805d174c74168cfcc3416ed96cf57574d329b68f3f4bdf927d9716a284170d8
2026-12-03 20:41:40 UTC  APPLY  places=10 changed=7 page_sha256=4ac95fe5c6662659c8be3212b2833415e803ff576e39622011cccbb66bfb18a1 answers_sha256=42570860106032976374a184bea4378308d3e8989736d17b8bf93e702c24a0ea unknown_commands=0
2026-12-03 20:41:40 UTC  DONE  all conditions hold
2026-12-03 20:45:03 UTC  DONE  all conditions hold
```
