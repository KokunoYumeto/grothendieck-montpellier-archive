# How the run worked: Q93_04_93_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_04_93_154

Page: cote 93, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:35 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=32
2026-12-02 09:11:53 UTC  CROP  P02 P02_c01.jpg scan_box=1338,29,1462,123 size=700x531
2026-12-02 09:11:54 UTC  CROP  P02 P02_c02.jpg scan_box=1522,45,1642,130 size=700x496
2026-12-02 09:11:54 UTC  CROP  P04 P04_c01.jpg scan_box=863,233,960,310 size=700x556
2026-12-02 09:11:54 UTC  CROP  P04 P04_c02.jpg scan_box=1023,231,1139,312 size=700x489
2026-12-02 09:11:54 UTC  CROP  P05 P05_c01.jpg scan_box=671,335,750,417 size=674x700
2026-12-02 09:11:55 UTC  CROP  P06 P06_c01.jpg scan_box=782,344,962,403 size=700x229
2026-12-02 09:11:55 UTC  CROP  P09 P09_c01.jpg scan_box=538,479,808,553 size=700x192
2026-12-02 09:11:55 UTC  CROP  P10 P10_c01.jpg scan_box=744,553,1160,641 size=700x148
2026-12-02 09:11:55 UTC  CROP  P10 P10_c02.jpg scan_box=1194,554,1326,644 size=700x477
2026-12-02 09:11:56 UTC  CROP  P11 P11_c01.jpg scan_box=274,674,367,722 size=700x361
2026-12-02 09:11:56 UTC  CROP  P12 P12_c01.jpg scan_box=642,663,721,716 size=700x470
2026-12-02 09:11:56 UTC  CROP  P13 P13_c01.jpg scan_box=988,651,1073,714 size=700x519
2026-12-02 09:11:56 UTC  CROP  P16 P16_c01.jpg scan_box=1339,773,1510,847 size=700x303
2026-12-02 09:11:56 UTC  CROP  P17 P17_c01.jpg scan_box=1260,866,1634,971 size=700x197
2026-12-02 09:11:57 UTC  CROP  P18 P18_c01.jpg scan_box=259,974,641,1091 size=700x214
2026-12-02 09:11:57 UTC  CROP  P19 P19_c01.jpg scan_box=806,988,1032,1068 size=700x248
2026-12-02 09:11:57 UTC  CROP  P21 P21_c01.jpg scan_box=1070,983,1268,1063 size=700x283
2026-12-02 09:11:57 UTC  CROP  P22 P22_c01.jpg scan_box=1257,972,1544,1066 size=700x229
2026-12-02 09:11:57 UTC  CROP  P23 P23_c01.jpg scan_box=1230,1073,1321,1165 size=692x700
2026-12-02 09:11:58 UTC  CROP  P24 P24_c01.jpg scan_box=495,1197,677,1294 size=700x373
2026-12-02 09:11:58 UTC  CROP  P25 P25_c01.jpg scan_box=1284,1162,1543,1267 size=700x284
2026-12-02 09:11:58 UTC  CROP  P27 P27_c01.jpg scan_box=978,1260,1487,1361 size=700x139
2026-12-02 09:11:58 UTC  CROP  P28 P28_c01.jpg scan_box=277,1447,719,1590 size=700x226
2026-12-02 09:11:58 UTC  CROP  P30 P30_c01.jpg scan_box=306,1862,844,1985 size=700x160
2026-12-02 09:11:59 UTC  CROP  P30 P30_c02.jpg scan_box=852,1863,1167,1944 size=700x180
2026-12-02 09:11:59 UTC  CROP  P32 P32_c01.jpg scan_box=687,2051,949,2130 size=700x211
2026-12-02 09:13:01 UTC  READINGS  places=22 letters=42 seen_sha256=9212b3fb66d071aef6627c8fec8d006392a54ee64b22fea0f9e0331be895c227
2026-12-02 09:13:29 UTC  CROP  P30 P30_c03.jpg scan_box=316,1893,406,1991 size=643x700
2026-12-02 09:14:57 UTC  CROP  X01 X01_c01.jpg scan_box=516,1010,851,1092 size=700x171 on=G03
2026-12-02 09:16:08 UTC  APPLY  places=22 changed=11 page_sha256=497c12f91d3c54bcc428187bd1b83d2ce90df006d970b2c9cf6966e0e1970d34 answers_sha256=31d9a438a78793ee3fdc9279db2f3b673fcbd47ac7c19e935b883ccf2b335663 unknown_commands=0
2026-12-02 09:16:08 UTC  DONE  all conditions hold
2026-12-02 09:43:19 UTC  APPLY  places=22 changed=11 page_sha256=497c12f91d3c54bcc428187bd1b83d2ce90df006d970b2c9cf6966e0e1970d34 answers_sha256=208572d0cc2966fa25e33ba4b90adcff8ce1f8f0d590f65fd4676a491c5a3711 unknown_commands=0
2026-12-02 09:43:19 UTC  DONE  all conditions hold
2026-12-02 09:47:18 UTC  DONE  all conditions hold
```
