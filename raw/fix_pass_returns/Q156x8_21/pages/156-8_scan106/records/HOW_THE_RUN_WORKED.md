# How the run worked: Q156x8_21_156-8_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_21_156-8_106

Page: cote 156-8, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 14:16:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:11:28 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=14
2026-12-03 14:12:21 UTC  CROP  P02 P02_c01.jpg scan_box=1102,186,1385,286 size=700x247
2026-12-03 14:12:22 UTC  CROP  P03 P03_c01.jpg scan_box=676,391,933,593 size=700x550
2026-12-03 14:12:22 UTC  CROP  P05 P05_c01.jpg scan_box=835,842,1155,979 size=700x300
2026-12-03 14:12:22 UTC  CROP  P05 P05_c02.jpg scan_box=1126,853,1455,939 size=700x183
2026-12-03 14:12:22 UTC  CROP  P06 P06_c01.jpg scan_box=466,891,703,987 size=700x284
2026-12-03 14:12:22 UTC  CROP  P07 P07_c01.jpg scan_box=750,908,904,989 size=700x368
2026-12-03 14:12:22 UTC  CROP  P08 P08_c01.jpg scan_box=873,968,1288,1161 size=700x326
2026-12-03 14:12:22 UTC  CROP  P08 P08_c02.jpg scan_box=1263,952,1659,1155 size=700x359
2026-12-03 14:12:23 UTC  CROP  P09 P09_c01.jpg scan_box=706,1252,1225,1394 size=700x192
2026-12-03 14:12:23 UTC  CROP  P10 P10_c01.jpg scan_box=534,1399,988,1602 size=700x313
2026-12-03 14:12:23 UTC  CROP  P10 P10_c02.jpg scan_box=1147,1378,1644,1520 size=700x200
2026-12-03 14:12:23 UTC  CROP  P11 P11_c01.jpg scan_box=283,1683,475,1772 size=700x324 on=G05
2026-12-03 14:12:23 UTC  CROP  P12 P12_c01.jpg scan_box=507,1660,615,1759 size=700x642 on=G05
2026-12-03 14:12:23 UTC  CROP  P13 P13_c01.jpg scan_box=920,1976,1092,2051 size=700x305
2026-12-03 14:12:24 UTC  CROP  P13 P13_c02.jpg scan_box=1133,1967,1381,2049 size=700x231
2026-12-03 14:12:24 UTC  CROP  P14 P14_c01.jpg scan_box=926,2090,1151,2191 size=700x314
2026-12-03 14:12:24 UTC  CROP  P14 P14_c02.jpg scan_box=1271,2087,1610,2297 size=700x434
2026-12-03 14:12:24 UTC  CROP  P15 P15_c01.jpg scan_box=20,1046,501,1285 size=700x348 on=G03
2026-12-03 14:12:24 UTC  CROP  P16 P16_c01.jpg scan_box=27,1880,502,2313 size=700x638
2026-12-03 14:13:53 UTC  READINGS  places=14 letters=25 seen_sha256=f59cc85b5b4f87dcaf8f9a5043dee1519568ccf6280fd71b357a0ffb340833aa
2026-12-03 14:14:59 UTC  CROP  P15 P15_c02.jpg scan_box=217,1139,381,1219 size=700x341 on=G03
2026-12-03 14:16:58 UTC  APPLY  places=14 changed=10 page_sha256=687d28242c07585630e0549aef98652fce93c28d8f78afb0b3a79a5a2c5dd21d answers_sha256=e01593e5f1fb8592fac9ca2169d8cc811ca1d7bbe801c3cf2423ccdd17490c45 unknown_commands=0
2026-12-03 14:16:58 UTC  DONE  all conditions hold
```
