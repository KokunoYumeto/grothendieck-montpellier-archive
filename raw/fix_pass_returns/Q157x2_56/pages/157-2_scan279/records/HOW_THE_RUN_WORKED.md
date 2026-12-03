# How the run worked: Q157x2_56_157-2_279

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_56_157-2_279

Page: cote 157-2, scan 279. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:41 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=26
2026-12-03 18:16:51 UTC  CROP  P01 P01_c01.jpg scan_box=847,113,934,176 size=700x507
2026-12-03 18:16:51 UTC  CROP  P02 P02_c01.jpg scan_box=598,195,763,259 size=700x272
2026-12-03 18:16:52 UTC  CROP  P04 P04_c01.jpg scan_box=906,336,964,402 size=615x700
2026-12-03 18:16:52 UTC  CROP  P05 P05_c01.jpg scan_box=1077,418,1271,497 size=700x285
2026-12-03 18:16:52 UTC  CROP  P06 P06_c01.jpg scan_box=1298,409,1525,508 size=700x305
2026-12-03 18:16:52 UTC  CROP  P09 P09_c01.jpg scan_box=1264,691,1396,754 size=700x334
2026-12-03 18:16:52 UTC  CROP  P11 P11_c01.jpg scan_box=859,778,1043,859 size=700x308
2026-12-03 18:16:52 UTC  CROP  P12 P12_c01.jpg scan_box=1239,763,1444,862 size=700x338
2026-12-03 18:16:52 UTC  CROP  P13 P13_c01.jpg scan_box=1455,968,1564,1035 size=700x430
2026-12-03 18:16:53 UTC  CROP  P14 P14_c01.jpg scan_box=506,1177,573,1249 size=651x700
2026-12-03 18:16:53 UTC  CROP  P15 P15_c01.jpg scan_box=720,1176,951,1251 size=700x227
2026-12-03 18:16:53 UTC  CROP  P17 P17_c01.jpg scan_box=944,1443,1153,1534 size=700x305
2026-12-03 18:16:53 UTC  CROP  P18 P18_c01.jpg scan_box=530,1582,669,1664 size=700x413
2026-12-03 18:16:53 UTC  CROP  P21 P21_c01.jpg scan_box=678,1777,777,1848 size=700x502
2026-12-03 18:16:53 UTC  CROP  P25 P25_c01.jpg scan_box=522,2162,973,2254 size=700x143 on=G07
2026-12-03 18:16:54 UTC  CROP  P26 P26_c01.jpg scan_box=1248,2144,1519,2228 size=700x217
2026-12-03 18:16:54 UTC  CROP  X01 X01_c01.jpg scan_box=818,1930,943,2001 size=700x398 on=G06
2026-12-03 18:18:49 UTC  READINGS  places=16 letters=16 seen_sha256=d3edfe404d3b1be6457cddfd37aebd95d2dd728d18866ec846382c9b6de5f2e5
2026-12-03 18:20:13 UTC  CROP  X01 X01_c02.jpg scan_box=818,2041,978,2116 size=700x328 on=G06
2026-12-03 18:21:32 UTC  APPLY  places=16 changed=10 page_sha256=981f329dfdd49bcb8eb458d21adacfcbec6565b23f59f474fcd4d76dd612fcb3 answers_sha256=ec3a924484ed40b90413f96d16dbdd0a6f7d6a37c689e14a4c297057e4d81f04 unknown_commands=0
2026-12-03 18:21:32 UTC  DONE  all conditions hold
```
