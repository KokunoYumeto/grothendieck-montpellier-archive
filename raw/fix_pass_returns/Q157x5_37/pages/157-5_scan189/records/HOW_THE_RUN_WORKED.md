# How the run worked: Q157x5_37_157-5_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_37_157-5_189

Page: cote 157-5, scan 189. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:46:29 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=13
2026-12-03 20:46:37 UTC  CROP  P06 P06_c01.jpg scan_box=206,1374,674,1550 size=700x263
2026-12-03 20:46:37 UTC  CROP  P09 P09_c01.jpg scan_box=406,1645,728,1777 size=700x287
2026-12-03 20:46:37 UTC  CROP  P10 P10_c01.jpg scan_box=885,1580,1412,1743 size=700x217
2026-12-03 20:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=998,1757,1394,1947 size=700x336
2026-12-03 20:46:37 UTC  CROP  P12 P12_c01.jpg scan_box=247,1947,459,2096 size=700x492
2026-12-03 20:46:37 UTC  CROP  P12 P12_c02.jpg scan_box=424,1926,860,2057 size=700x210
2026-12-03 20:46:37 UTC  CROP  P13 P13_c01.jpg scan_box=245,2065,537,2188 size=700x295
2026-12-03 20:46:37 UTC  CROP  P01 P01_c01.jpg scan_box=676,250,1081,376 size=700x218
2026-12-03 20:46:37 UTC  CROP  P05 P05_c01.jpg scan_box=192,1131,878,1339 size=700x212
2026-12-03 20:46:47 UTC  CROP  P02 P02_c01.jpg scan_box=923,350,1459,525 size=700x229
2026-12-03 20:46:48 UTC  CROP  P03 P03_c01.jpg scan_box=367,582,774,743 size=700x277
2026-12-03 20:46:48 UTC  CROP  P04 P04_c01.jpg scan_box=441,873,1046,1057 size=700x213
2026-12-03 20:46:57 UTC  READINGS  places=6 letters=6 seen_sha256=40e49d795291ad3cda14e9306f035abde533ee3555e5102ed2d284d659a1a92d
2026-12-03 20:47:05 UTC  CROP  X01 X01_c01.jpg scan_box=474,581,655,714 size=700x514 on=G01
2026-12-03 20:47:12 UTC  READINGS  places=6 letters=6 seen_sha256=50a331c343b876408d1a5928a4e71c22c08acc6831304f92463434d55eeceafa
2026-12-03 20:47:36 UTC  APPLY  places=6 changed=6 page_sha256=a4a3cc4027f51b4ef980d3e066bc9b8dddd8bc10d7e1efdf1c62b5906fd56056 answers_sha256=96f5a26dd72ef47d72b1fb4c3e88c3c70bc1a63d440f8bbdead1cf90bda75d52 unknown_commands=0
2026-12-03 20:47:36 UTC  DONE  all conditions hold
2026-12-03 20:47:56 UTC  DONE  all conditions hold
```
