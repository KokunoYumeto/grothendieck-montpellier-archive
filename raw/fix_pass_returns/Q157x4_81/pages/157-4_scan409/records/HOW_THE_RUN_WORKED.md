# How the run worked: Q157x4_81_157-4_409

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_81_157-4_409

Page: cote 157-4, scan 409. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:15:17 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=9
2026-12-03 17:17:00 UTC  CROP  P01 P01_c01.jpg scan_box=186,1399,601,1536 size=700x231
2026-12-03 17:17:01 UTC  CROP  P01 P01_c02.jpg scan_box=581,760,769,917 size=700x585
2026-12-03 17:17:01 UTC  CROP  P02 P02_c01.jpg scan_box=1241,1044,1562,1221 size=700x386
2026-12-03 17:17:01 UTC  CROP  P03 P03_c01.jpg scan_box=1328,1399,1447,1509 size=700x647
2026-12-03 17:17:01 UTC  CROP  P04 P04_c01.jpg scan_box=324,1535,446,1730 size=438x700
2026-12-03 17:17:01 UTC  CROP  P05 P05_c01.jpg scan_box=645,1671,780,1848 size=534x700 on=G02
2026-12-03 17:17:02 UTC  CROP  P06 P06_c01.jpg scan_box=1302,1811,1545,1911 size=700x288
2026-12-03 17:17:02 UTC  CROP  P07 P07_c01.jpg scan_box=414,1880,647,1980 size=700x300
2026-12-03 17:17:02 UTC  CROP  P07 P07_c02.jpg scan_box=770,2234,954,2346 size=700x426 on=page.jpg
2026-12-03 17:17:02 UTC  CROP  P08 P08_c01.jpg scan_box=1322,1995,1546,2064 size=700x216
2026-12-03 17:17:02 UTC  CROP  P09 P09_c01.jpg scan_box=1263,2085,1440,2142 size=700x225
2026-12-03 17:18:35 UTC  READINGS  places=9 letters=9 seen_sha256=d2d5bcb54462a4c8632c3f58933810a9ff59e72bca1c014f7558325f08649af0
2026-12-03 17:21:49 UTC  APPLY  places=9 changed=7 page_sha256=e4487a54e9b761ba86f9322bbbf3eb9771693411c004fd18e94061e9d42fe121 answers_sha256=bfa4ea5709defb5317f907deeb107f57fd35b4083053dd7ffcc5adc07b01226c unknown_commands=0
2026-12-03 17:21:50 UTC  DONE  all conditions hold
2026-12-03 17:22:17 UTC  DONE  all conditions hold
```
