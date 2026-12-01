# How the run worked: WT34A_34_121

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run WT34A_34_121

Page: cote 34, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 14:38:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 14:33:51 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=8
2026-12-01 14:34:17 UTC  CROP  P11 P11_c01.jpg scan_box=286,1088,538,1171 size=700x231
2026-12-01 14:34:18 UTC  CROP  P11 P11_c02.jpg scan_box=534,1028,793,1102 size=700x200
2026-12-01 14:34:18 UTC  CROP  P11 P11_c03.jpg scan_box=782,1008,1132,1087 size=700x158
2026-12-01 14:34:18 UTC  CROP  P12 P12_c01.jpg scan_box=826,1066,1155,1122 size=700x119
2026-12-01 14:34:18 UTC  CROP  P13 P13_c01.jpg scan_box=561,1130,710,1218 size=700x413
2026-12-01 14:34:19 UTC  CROP  P14 P14_c01.jpg scan_box=1142,1121,1390,1174 size=700x150
2026-12-01 14:34:19 UTC  CROP  P20 P20_c01.jpg scan_box=1492,1658,1587,1739 size=700x597
2026-12-01 14:34:20 UTC  CROP  P20 P20_c02.jpg scan_box=1575,1664,1664,1734 size=700x551
2026-12-01 14:34:20 UTC  CROP  P22 P22_c01.jpg scan_box=966,1705,1283,1809 size=700x230
2026-12-01 14:34:20 UTC  CROP  P22 P22_c02.jpg scan_box=1035,1735,1185,1814 size=700x369
2026-12-01 14:34:20 UTC  CROP  P22 P22_c03.jpg scan_box=754,1587,875,1668 size=700x469
2026-12-01 14:34:21 UTC  CROP  P23 P23_c01.jpg scan_box=1212,1750,1396,1844 size=700x358
2026-12-01 14:34:21 UTC  CROP  P24 P24_c01.jpg scan_box=830,1836,1166,1914 size=700x162
2026-12-01 14:35:06 UTC  READINGS  places=8 letters=12 seen_sha256=1c31d72d5c519ebb8240c0bdd63573c6e7f4dc5ac2cf3db0ffb34b173cbd0e60
2026-12-01 14:35:26 UTC  CROP  P11 P11_c04.jpg scan_box=286,1093,425,1159 size=700x332 on=G01
2026-12-01 14:35:26 UTC  CROP  P11 P11_c05.jpg scan_box=406,1089,550,1155 size=700x321 on=G01
2026-12-01 14:35:26 UTC  CROP  P20 P20_c03.jpg scan_box=974,1361,1041,1444 size=565x700 on=G01
2026-12-01 14:35:26 UTC  CROP  P20 P20_c04.jpg scan_box=1622,1284,1680,1343 size=688x700 on=G01
2026-12-01 14:35:27 UTC  CROP  P23 P23_c02.jpg scan_box=1135,1778,1253,1838 size=700x356 on=G02
2026-12-01 14:35:27 UTC  CROP  P24 P24_c02.jpg scan_box=925,1833,1109,1901 size=700x259 on=G02
2026-12-01 14:35:58 UTC  APPLY  places=8 changed=0 page_sha256=36609d45bfead16daf9a83d7db1be3db3879487e617f87bab21f40717a28d1ca answers_sha256=0ac8d0d974a54828414071fd99dd7b98ed6291f2e8aad05b2812f74f092cb2ae unknown_commands=0
2026-12-01 14:35:59 UTC  DONE  all conditions hold
2026-12-01 14:36:29 UTC  DONE  all conditions hold
2026-12-01 14:38:41 UTC  READINGS  places=8 letters=12 seen_sha256=4cd709acf431173d7bc67d2735f4ecb62fe9fd8ce3e940967ed75371f0cce0f6
2026-12-01 14:38:41 UTC  APPLY  places=8 changed=0 page_sha256=36609d45bfead16daf9a83d7db1be3db3879487e617f87bab21f40717a28d1ca answers_sha256=0ac8d0d974a54828414071fd99dd7b98ed6291f2e8aad05b2812f74f092cb2ae unknown_commands=0
2026-12-01 14:38:41 UTC  DONE  all conditions hold
2026-12-01 14:38:43 UTC  DONE  all conditions hold
```
