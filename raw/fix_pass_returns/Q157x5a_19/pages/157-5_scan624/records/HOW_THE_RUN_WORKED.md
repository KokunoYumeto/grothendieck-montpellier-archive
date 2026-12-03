# How the run worked: Q157x5a_19_157-5_624

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_19_157-5_624

Page: cote 157-5, scan 624. Written by tools/done.py from out/progress.log, 2026-12-03 16:19:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:12 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=27
2026-12-03 16:09:25 UTC  CROP  P02 P02_c01.jpg scan_box=452,33,933,128 size=700x138
2026-12-03 16:09:25 UTC  CROP  P04 P04_c01.jpg scan_box=229,551,427,669 size=700x417
2026-12-03 16:09:25 UTC  CROP  P05 P05_c01.jpg scan_box=430,737,525,837 size=665x700
2026-12-03 16:09:26 UTC  CROP  P06 P06_c01.jpg scan_box=1085,688,1284,807 size=700x419
2026-12-03 16:09:26 UTC  CROP  P07 P07_c01.jpg scan_box=679,802,959,914 size=700x280
2026-12-03 16:09:26 UTC  CROP  P09 P09_c01.jpg scan_box=963,1183,1094,1282 size=700x529
2026-12-03 16:09:26 UTC  CROP  P10 P10_c01.jpg scan_box=884,1222,1276,1359 size=700x245
2026-12-03 16:09:27 UTC  CROP  P10 P10_c02.jpg scan_box=1237,1188,1666,1324 size=700x222
2026-12-03 16:09:27 UTC  CROP  P14 P14_c01.jpg scan_box=1237,1473,1394,1586 size=700x504 on=G04
2026-12-03 16:09:27 UTC  CROP  P17 P17_c01.jpg scan_box=760,1912,863,1983 size=700x483
2026-12-03 16:09:27 UTC  CROP  P18 P18_c01.jpg scan_box=465,1960,796,2113 size=700x324
2026-12-03 16:09:27 UTC  CROP  P18 P18_c02.jpg scan_box=766,1943,1066,2084 size=700x329
2026-12-03 16:09:28 UTC  CROP  P25 P25_c01.jpg scan_box=760,2244,924,2350 size=700x452
2026-12-03 16:09:28 UTC  CROP  P27 P27_c01.jpg scan_box=962,2267,1186,2346 size=700x247
2026-12-03 16:09:28 UTC  CROP  P28 P28_c01.jpg scan_box=3,1220,384,1640 size=635x700
2026-12-03 16:09:29 UTC  CROP  P28 P28_c02.jpg scan_box=47,925,459,1309 size=700x652
2026-12-03 16:09:29 UTC  CROP  P29 P29_c01.jpg scan_box=7,1855,324,2354 size=445x700
2026-12-03 16:12:52 UTC  READINGS  places=14 letters=14 seen_sha256=5ad6be8a50045d6a839061c5dd4ca9dbd7fef85738f016829e7fc10fcd064d87
2026-12-03 16:16:00 UTC  CROP  X01 X01_c01.jpg scan_box=934,617,1028,672 size=700x410 on=G02
2026-12-03 16:19:01 UTC  APPLY  places=14 changed=13 page_sha256=102e2158b57557792cab3ba203fcaadb78c4c48f54856bb5341410abbcf25d84 answers_sha256=af42bcce89ac9c9449898a484eca0d65aa9f24ff10478918a1e686ddd7f391b4 unknown_commands=0
2026-12-03 16:19:01 UTC  DONE  all conditions hold
2026-12-03 16:19:52 UTC  DONE  all conditions hold
```
