# How the run worked: Q156x9_03_156-9_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_03_156-9_015

Page: cote 156-9, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 12:45:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:40:35 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-03 12:41:33 UTC  CROP  P01 P01_c01.jpg scan_box=1470,121,1569,196 size=700x530
2026-12-03 12:41:34 UTC  CROP  P02 P02_c01.jpg scan_box=1115,215,1283,283 size=700x283
2026-12-03 12:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=496,397,1125,511 size=700x127
2026-12-03 12:41:35 UTC  CROP  P04 P04_c01.jpg scan_box=495,526,755,642 size=700x312
2026-12-03 12:41:35 UTC  CROP  P04 P04_c02.jpg scan_box=814,545,1096,746 size=700x499
2026-12-03 12:41:36 UTC  CROP  P05 P05_c01.jpg scan_box=996,929,1224,1006 size=700x236
2026-12-03 12:41:36 UTC  CROP  P06 P06_c01.jpg scan_box=551,1062,910,1129 size=700x131
2026-12-03 12:41:37 UTC  CROP  P06 P06_c02.jpg scan_box=1203,1080,1510,1177 size=700x221
2026-12-03 12:41:37 UTC  CROP  P07 P07_c01.jpg scan_box=1025,1190,1304,1291 size=700x253
2026-12-03 12:41:37 UTC  CROP  P07 P07_c02.jpg scan_box=1404,1164,1672,1288 size=700x324 on=page.jpg
2026-12-03 12:41:38 UTC  CROP  P08 P08_c01.jpg scan_box=279,1334,407,1436 size=700x558
2026-12-03 12:41:38 UTC  CROP  P09 P09_c01.jpg scan_box=769,1398,876,1485 size=700x569
2026-12-03 12:41:39 UTC  CROP  P12 P12_c01.jpg scan_box=306,1624,493,1704 size=700x299
2026-12-03 12:41:39 UTC  CROP  P13 P13_c01.jpg scan_box=856,1584,1059,1666 size=700x283
2026-12-03 12:41:40 UTC  CROP  P14 P14_c01.jpg scan_box=401,1740,500,1836 size=700x679
2026-12-03 12:41:40 UTC  CROP  P15 P15_c01.jpg scan_box=1460,1693,1552,1778 size=700x647
2026-12-03 12:41:40 UTC  CROP  P16 P16_c01.jpg scan_box=516,1904,828,2015 size=700x249
2026-12-03 12:41:41 UTC  CROP  P16 P16_c02.jpg scan_box=890,1886,1067,2040 size=700x609
2026-12-03 12:41:41 UTC  CROP  P16 P16_c03.jpg scan_box=1047,1899,1298,2010 size=700x310
2026-12-03 12:41:42 UTC  CROP  P16 P16_c04.jpg scan_box=1339,1861,1670,1998 size=700x290
2026-12-03 12:41:42 UTC  CROP  P17 P17_c01.jpg scan_box=960,2023,1133,2111 size=700x356
2026-12-03 12:42:59 UTC  READINGS  places=17 letters=30 seen_sha256=339bdf34e9fbc1cecdf403d0bfbdeac13be29d80b0d06f2e6ae32ef8a0968b1a
2026-12-03 12:45:39 UTC  APPLY  places=17 changed=12 page_sha256=b567dd41bdc88feff6f16f40b39ad7312588438cdb9338e0f64d7e710ec91037 answers_sha256=0689cb95f7565ce1e908d08d629212b3ff45460ba79f4b7944078b3c1f1a98a6 unknown_commands=0
2026-12-03 12:45:39 UTC  DONE  all conditions hold
```
