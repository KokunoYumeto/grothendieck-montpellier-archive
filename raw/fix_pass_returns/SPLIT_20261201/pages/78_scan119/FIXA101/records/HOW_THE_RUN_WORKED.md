# How the run worked: FIXA101_78_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_119

Page: cote 78, scan 119. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:14:33 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:14:51 UTC  CROP  P01 P01_c01.jpg scan_box=363,111,555,273 size=700x591
2026-12-01 15:14:51 UTC  CROP  P01 P01_c02.jpg scan_box=510,140,768,286 size=700x396
2026-12-01 15:14:51 UTC  CROP  P01 P01_c03.jpg scan_box=801,151,948,276 size=700x595
2026-12-01 15:14:51 UTC  CROP  P01 P01_c04.jpg scan_box=943,120,1392,282 size=700x253
2026-12-01 15:14:51 UTC  CROP  P01 P01_c05.jpg scan_box=1391,172,1619,283 size=700x341
2026-12-01 15:14:51 UTC  CROP  P02 P02_c01.jpg scan_box=761,282,1064,424 size=700x328
2026-12-01 15:14:51 UTC  CROP  P02 P02_c02.jpg scan_box=1117,306,1423,411 size=700x240
2026-12-01 15:14:51 UTC  CROP  P02 P02_c03.jpg scan_box=1416,308,1684,409 size=700x264
2026-12-01 15:14:51 UTC  CROP  P03 P03_c01.jpg scan_box=304,451,437,536 size=700x447
2026-12-01 15:14:51 UTC  CROP  P04 P04_c01.jpg scan_box=366,529,548,680 size=700x581
2026-12-01 15:14:52 UTC  CROP  P04 P04_c02.jpg scan_box=520,556,729,684 size=700x429
2026-12-01 15:14:52 UTC  CROP  P04 P04_c03.jpg scan_box=787,534,1180,689 size=700x276
2026-12-01 15:14:52 UTC  CROP  P05 P05_c01.jpg scan_box=528,706,974,822 size=700x182
2026-12-01 15:14:52 UTC  CROP  P05 P05_c02.jpg scan_box=979,684,1492,821 size=700x187
2026-12-01 15:14:52 UTC  CROP  P07 P07_c01.jpg scan_box=1186,819,1461,950 size=700x333
2026-12-01 15:14:52 UTC  CROP  P08 P08_c01.jpg scan_box=663,1012,1024,1132 size=700x233
2026-12-01 15:14:52 UTC  CROP  P08 P08_c02.jpg scan_box=1112,1019,1385,1126 size=700x274
2026-12-01 15:14:52 UTC  CROP  P09 P09_c01.jpg scan_box=850,1425,1050,1550 size=700x438
2026-12-01 15:14:52 UTC  CROP  P10 P10_c01.jpg scan_box=303,1680,407,1775 size=700x639
2026-12-01 15:14:52 UTC  CROP  P11 P11_c01.jpg scan_box=732,1727,1049,1807 size=700x177
2026-12-01 15:14:52 UTC  CROP  P12 P12_c01.jpg scan_box=470,1803,918,1939 size=700x212
2026-12-01 15:14:52 UTC  CROP  P13 P13_c01.jpg scan_box=695,2033,927,2136 size=700x311
2026-12-01 15:14:52 UTC  CROP  P13 P13_c02.jpg scan_box=1037,2035,1309,2124 size=700x229
2026-12-01 15:14:52 UTC  CROP  P15 P15_c01.jpg scan_box=1033,2259,1123,2334 size=700x583
2026-12-01 15:14:52 UTC  CROP  P16 P16_c01.jpg scan_box=1274,2248,1460,2342 size=700x354
2026-12-01 15:15:18 UTC  READINGS  places=14 letters=19 seen_sha256=039d01407614d5e0d44dd740d13babc2c0a05dcd1ba91673cd824ce76f62dcb7
2026-12-01 15:15:57 UTC  CROP  P08 P08_c03.jpg scan_box=711,1036,880,1130 size=700x389
2026-12-01 15:15:57 UTC  CROP  P02 P02_c04.jpg scan_box=1560,331,1684,409 size=700x440
2026-12-01 15:16:43 UTC  APPLY  places=14 changed=1 page_sha256=e68caf45cdd1808153fb19efdb9af5c6c8567fa5f8a39f652a3351af37afdb85 answers_sha256=0ef3ce5b6dd6d907392d7970093933cd147ca89a35226383517cabe07d1de68f unknown_commands=0
2026-12-01 15:16:44 UTC  DONE  all conditions hold
2026-12-01 15:43:57 UTC  DONE  all conditions hold
```
