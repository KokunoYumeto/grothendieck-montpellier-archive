# How the run worked: Q64_23_64_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_23_64_074

Page: cote 64, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:28 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:57:38 UTC  CROP  P01 P01_c01.jpg scan_box=551,407,975,510 size=700x170
2026-12-03 15:57:38 UTC  CROP  P03 P03_c01.jpg scan_box=1403,714,1628,801 size=700x271
2026-12-03 15:57:39 UTC  CROP  P04 P04_c01.jpg scan_box=232,878,429,970 size=700x327
2026-12-03 15:57:39 UTC  CROP  P05 P05_c01.jpg scan_box=774,827,892,921 size=700x558
2026-12-03 15:57:39 UTC  CROP  P06 P06_c01.jpg scan_box=239,982,535,1109 size=700x300
2026-12-03 15:57:39 UTC  CROP  P06 P06_c02.jpg scan_box=478,968,821,1099 size=700x267
2026-12-03 15:57:40 UTC  CROP  P07 P07_c01.jpg scan_box=242,1179,431,1272 size=700x344
2026-12-03 15:57:40 UTC  CROP  P07 P07_c02.jpg scan_box=604,1116,1043,1238 size=700x195
2026-12-03 15:57:40 UTC  CROP  P08 P08_c01.jpg scan_box=378,1283,500,1352 size=700x396
2026-12-03 15:57:40 UTC  CROP  P09 P09_c01.jpg scan_box=864,1237,964,1325 size=700x616
2026-12-03 15:57:41 UTC  CROP  P13 P13_c01.jpg scan_box=1016,1866,1488,1954 size=700x131
2026-12-03 15:57:41 UTC  CROP  P14 P14_c01.jpg scan_box=1014,1928,1259,2034 size=700x303
2026-12-03 15:57:41 UTC  CROP  P15 P15_c01.jpg scan_box=1298,1933,1461,2042 size=700x468
2026-12-03 15:57:41 UTC  CROP  P17 P17_c01.jpg scan_box=1140,2024,1246,2091 size=700x442
2026-12-03 15:59:24 UTC  READINGS  places=12 letters=22 seen_sha256=ab22909a62df6359e98eb24d0cb961512ec1891b3cd3dca619c3245701128d39
2026-12-03 16:00:46 UTC  CROP  P06 P06_c03.jpg scan_box=523,973,618,1050 size=700x567
2026-12-03 16:00:46 UTC  CROP  X01 X01_c01.jpg scan_box=1211,580,1329,690 size=700x653 on=G01
2026-12-03 16:04:27 UTC  APPLY  places=12 changed=5 page_sha256=b604afc28cf38cabcc73540c93f5389f2e2414d2c6182ceadcbb4ec18ac57e2c answers_sha256=00eb235bca9a6cc1d53a69a930fead0d4ed08cb9378fef6982d1d9c73bfa0c03 unknown_commands=0
2026-12-03 16:04:27 UTC  DONE  all conditions hold
2026-12-03 16:11:31 UTC  DONE  all conditions hold
```
