# How the run worked: Q85_02_85_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_02_85_011

Page: cote 85, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 08:48:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:52 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=23
2026-12-03 08:41:40 UTC  CROP  P01 P01_c01.jpg scan_box=708,68,1139,176 size=700x175
2026-12-03 08:41:40 UTC  CROP  P03 P03_c01.jpg scan_box=561,180,704,258 size=700x382
2026-12-03 08:41:40 UTC  CROP  P09 P09_c01.jpg scan_box=570,550,746,631 size=700x322
2026-12-03 08:41:40 UTC  CROP  P11 P11_c01.jpg scan_box=712,634,1002,716 size=700x198
2026-12-03 08:41:41 UTC  CROP  P13 P13_c01.jpg scan_box=878,883,1176,996 size=700x265
2026-12-03 08:41:41 UTC  CROP  P14 P14_c01.jpg scan_box=807,1004,1307,1083 size=700x111
2026-12-03 08:41:41 UTC  CROP  P15 P15_c01.jpg scan_box=538,1093,661,1157 size=700x364
2026-12-03 08:41:41 UTC  CROP  P17 P17_c01.jpg scan_box=1092,1148,1374,1246 size=700x243
2026-12-03 08:41:41 UTC  CROP  P18 P18_c01.jpg scan_box=512,1231,813,1344 size=700x263
2026-12-03 08:41:41 UTC  CROP  P20 P20_c01.jpg scan_box=1450,1438,1577,1525 size=700x480
2026-12-03 08:41:42 UTC  CROP  P21 P21_c01.jpg scan_box=926,1548,1331,1619 size=700x123
2026-12-03 08:41:42 UTC  CROP  P23 P23_c01.jpg scan_box=843,1654,1120,1745 size=700x230
2026-12-03 08:41:42 UTC  CROP  P24 P24_c01.jpg scan_box=15,668,253,935 size=624x700
2026-12-03 08:41:42 UTC  CROP  P24 P24_c02.jpg scan_box=17,917,253,1191 size=603x700
2026-12-03 08:41:42 UTC  CROP  P24 P24_c03.jpg scan_box=21,1140,253,1306 size=700x501
2026-12-03 08:43:00 UTC  READINGS  places=13 letters=24 seen_sha256=7fe812af963c890ac64bd2e8a79d72c2ce154903a925856ba0f37d71e70a7483
2026-12-03 08:44:11 UTC  CROP  P01 P01_c02.jpg scan_box=1041,68,1144,171 size=700x700
2026-12-03 08:44:12 UTC  CROP  P17 P17_c02.jpg scan_box=1255,1153,1344,1241 size=700x692
2026-12-03 08:46:27 UTC  APPLY-STOPPED  rows P14 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:48:08 UTC  APPLY-STOPPED  rows P14 and P24 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:48:08 UTC  APPLY  places=13 changed=6 page_sha256=27713d64f87703106b3ab69374e88f8057c1a7c070b86c03f168879d2fb68259 answers_sha256=c00b52f3a27e2b53e614d02100ecdae37c598422d98ae25e6841d5fc794be620 unknown_commands=0
2026-12-03 08:48:08 UTC  DONE  all conditions hold
```
