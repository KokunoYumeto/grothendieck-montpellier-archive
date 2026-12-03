# How the run worked: Q156x9_05_156-9_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_05_156-9_025

Page: cote 156-9, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: X01 (none (G04 x0.97)).

## The log

```
2026-12-03 15:24:44 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=22
2026-12-03 15:25:58 UTC  CROP  P01 P01_c01.jpg scan_box=912,110,1190,206 size=700x242
2026-12-03 15:25:59 UTC  CROP  P03 P03_c01.jpg scan_box=377,332,1003,433 size=700x113
2026-12-03 15:25:59 UTC  CROP  P04 P04_c01.jpg scan_box=283,433,665,530 size=700x178
2026-12-03 15:26:00 UTC  CROP  P04 P04_c02.jpg scan_box=1271,417,1582,516 size=700x223
2026-12-03 15:26:00 UTC  CROP  P05 P05_c01.jpg scan_box=433,562,788,654 size=700x181
2026-12-03 15:26:01 UTC  CROP  P06 P06_c01.jpg scan_box=966,666,1505,799 size=700x173
2026-12-03 15:26:01 UTC  CROP  P08 P08_c01.jpg scan_box=1009,842,1291,945 size=700x256
2026-12-03 15:26:01 UTC  CROP  P09 P09_c01.jpg scan_box=685,944,1005,1008 size=700x140
2026-12-03 15:26:02 UTC  CROP  P10 P10_c01.jpg scan_box=303,1063,443,1120 size=700x285
2026-12-03 15:26:02 UTC  CROP  P12 P12_c01.jpg scan_box=1486,1304,1614,1401 size=700x530
2026-12-03 15:26:02 UTC  CROP  P15 P15_c01.jpg scan_box=245,2062,421,2149 size=700x346
2026-12-03 15:26:03 UTC  CROP  P16 P16_c01.jpg scan_box=1166,2042,1284,2101 size=700x350
2026-12-03 15:26:03 UTC  CROP  P18 P18_c01.jpg scan_box=392,2152,575,2199 size=700x180
2026-12-03 15:26:03 UTC  CROP  P19 P19_c01.jpg scan_box=1404,2111,1540,2168 size=700x293
2026-12-03 15:26:03 UTC  CROP  P20 P20_c01.jpg scan_box=721,2195,890,2282 size=700x360
2026-12-03 15:26:04 UTC  CROP  P22 P22_c01.jpg scan_box=1188,2271,1626,2338 size=700x107
2026-12-03 15:26:04 UTC  CROP  P23 P23_c01.jpg scan_box=1364,1804,1652,1964 size=700x389 on=page.jpg
2026-12-03 15:26:04 UTC  CROP  P24 P24_c01.jpg scan_box=22,1948,475,2259 size=700x481 on=G04
2026-12-03 15:27:32 UTC  CROP  P23 P23_c02.jpg scan_box=1364,1704,1668,1804 size=700x230 on=page.jpg
2026-12-03 15:27:33 UTC  CROP  P24 P24_c02.jpg scan_box=22,2049,277,2259 size=700x576 on=G04
2026-12-03 15:28:58 UTC  READINGS  places=17 letters=31 seen_sha256=0aa8d01c39357909e8564bfa4af4d9f0d158f41fea0a5dca9e0d5cbb22395adc
2026-12-03 15:30:41 UTC  CROP  P23 P23_c03.jpg scan_box=21,1949,491,2261 size=700x465 on=G04
2026-12-03 15:32:14 UTC  APPLY  places=17 changed=9 page_sha256=bebef9e9acfc3fed0875ce2b954ebd669cfa47dadda6d897f548c3e04603d702 answers_sha256=854d70869f38ed6cf8b1e2550048169b6c0c8c544b4ff11eddeda80325ddb538 unknown_commands=0
2026-12-03 15:32:14 UTC  DONE  all conditions hold
```
