# How the run worked: P79_18_79_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_18_79_209

Page: cote 79, scan 209. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:40:31 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=12
2026-12-01 18:41:09 UTC  CROP  P04 P04_c01.jpg scan_box=1000,589,1277,713 size=700x313
2026-12-01 18:41:10 UTC  CROP  P04 P04_c02.jpg scan_box=1046,766,1353,881 size=700x262
2026-12-01 18:41:10 UTC  CROP  P04 P04_c03.jpg scan_box=467,329,885,522 size=700x323
2026-12-01 18:41:11 UTC  CROP  P04 P04_c04.jpg scan_box=1057,271,1411,545 size=700x542
2026-12-01 18:41:12 UTC  CROP  P04 P04_c05.jpg scan_box=1377,564,1661,755 size=700x471
2026-12-01 18:41:12 UTC  CROP  P04 P04_c06.jpg scan_box=1388,758,1669,939 size=700x451
2026-12-01 18:41:13 UTC  CROP  P07 P07_c01.jpg scan_box=596,1259,711,1354 size=700x578
2026-12-01 18:41:14 UTC  CROP  P09 P09_c01.jpg scan_box=709,1443,842,1533 size=700x474 on=G03
2026-12-01 18:41:14 UTC  CROP  P09 P09_c02.jpg scan_box=979,1431,1260,1607 size=700x438
2026-12-01 18:41:15 UTC  CROP  P12 P12_c01.jpg scan_box=639,2076,1082,2179 size=700x163 on=G05
2026-12-01 18:41:15 UTC  CROP  P12 P12_c02.jpg scan_box=1070,2044,1504,2149 size=700x169 on=G05
2026-12-01 18:41:16 UTC  CROP  P13 P13_c01.jpg scan_box=882,2130,1324,2256 size=700x200 on=G05
2026-12-01 18:42:10 UTC  READINGS  places=9 letters=18 seen_sha256=ca5d515529d64f574b9ac1fb5e06ba177b0dfd72946ae5664f373775aba06ee8
2026-12-01 18:43:39 UTC  APPLY  places=9 changed=1 page_sha256=e5f8e6675581eb6f2907a55061c86ae6a008bdf09a35d7541cbf6e9d0427eedd answers_sha256=769b19b601523a5479080f11d2ac6bf1102fe3a781e6152dce43ae322994cc80 unknown_commands=0
2026-12-01 18:43:39 UTC  DONE  all conditions hold
```
