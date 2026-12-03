# How the run worked: Q29_06_29_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_06_29_204

Page: cote 29, scan 204. Written by tools/done.py from out/progress.log, 2026-12-03 09:29:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 5 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:11:10 UTC  PLACES  places=28 pictures=5 his=2 placed_by_map=35
2026-12-03 09:13:04 UTC  CROP  P04 P04_c01.jpg scan_box=1125,123,1658,241 size=700x155
2026-12-03 09:13:04 UTC  CROP  P12 P12_c01.jpg scan_box=1266,586,1525,680 size=700x254
2026-12-03 09:13:05 UTC  CROP  P13 P13_c01.jpg scan_box=781,693,1019,771 size=700x229
2026-12-03 09:13:05 UTC  CROP  P15 P15_c01.jpg scan_box=536,874,798,974 size=700x267
2026-12-03 09:13:05 UTC  CROP  P15 P15_c02.jpg scan_box=812,869,1227,1034 size=700x278
2026-12-03 09:13:05 UTC  CROP  P15 P15_c03.jpg scan_box=1241,853,1481,947 size=700x274
2026-12-03 09:13:05 UTC  CROP  P16 P16_c01.jpg scan_box=400,1068,738,1139 size=700x147
2026-12-03 09:13:05 UTC  CROP  P18 P18_c01.jpg scan_box=274,1117,572,1191 size=700x174
2026-12-03 09:13:06 UTC  CROP  P19 P19_c01.jpg scan_box=770,1048,957,1129 size=700x303
2026-12-03 09:13:06 UTC  CROP  P20 P20_c01.jpg scan_box=890,1146,1081,1237 size=700x334
2026-12-03 09:13:06 UTC  CROP  P21 P21_c01.jpg scan_box=1011,1205,1188,1281 size=700x301
2026-12-03 09:13:06 UTC  CROP  P23 P23_c01.jpg scan_box=1469,1450,1668,1541 size=700x320
2026-12-03 09:13:06 UTC  CROP  P24 P24_c01.jpg scan_box=712,1666,830,1757 size=700x540
2026-12-03 09:13:06 UTC  CROP  P25 P25_c01.jpg scan_box=803,1637,1031,1736 size=700x304
2026-12-03 09:13:07 UTC  CROP  P29 P29_c01.jpg scan_box=314,1781,857,1869 size=700x113
2026-12-03 09:13:07 UTC  CROP  P30 P30_c01.jpg scan_box=1213,1811,1405,1876 size=700x237
2026-12-03 09:13:07 UTC  CROP  P31 P31_c01.jpg scan_box=321,1892,432,1965 size=700x460
2026-12-03 09:13:07 UTC  CROP  P32 P32_c01.jpg scan_box=327,1973,412,2023 size=700x412
2026-12-03 09:13:07 UTC  CROP  P34 P34_c01.jpg scan_box=732,2015,986,2095 size=700x220
2026-12-03 09:13:07 UTC  CROP  P36 P36_c01.jpg scan_box=19,780,320,1249 size=449x700 on=page.jpg
2026-12-03 09:13:07 UTC  CROP  P36 P36_c02.jpg scan_box=22,388,320,845 size=456x700 on=page.jpg
2026-12-03 09:13:08 UTC  CROP  P36 P36_c03.jpg scan_box=26,22,309,453 size=460x700 on=page.jpg
2026-12-03 09:13:08 UTC  CROP  P37 P37_c01.jpg scan_box=26,1301,316,1546 size=700x591 on=page.jpg
2026-12-03 09:15:14 UTC  CROP  P36 P36_c04.jpg scan_box=171,791,331,1252 size=243x700 on=page.jpg
2026-12-03 09:15:15 UTC  CROP  P36 P36_c05.jpg scan_box=175,380,331,841 size=237x700 on=page.jpg
2026-12-03 09:15:15 UTC  CROP  P36 P36_c06.jpg scan_box=171,22,331,453 size=260x700 on=page.jpg
2026-12-03 09:15:15 UTC  CROP  P37 P37_c02.jpg scan_box=41,1336,293,1523 size=700x519 on=page.jpg
2026-12-03 09:15:15 UTC  CROP  P19 P19_c02.jpg scan_box=565,1105,945,1169 size=700x118
2026-12-03 09:15:15 UTC  CROP  P08 P08_c01.jpg scan_box=723,518,911,595 size=700x287
2026-12-03 09:15:15 UTC  CROP  P27 P27_c01.jpg scan_box=1104,1730,1218,1798 size=700x418
2026-12-03 09:17:20 UTC  READINGS  places=28 letters=55 seen_sha256=1c69477b74e27c45109260aadc6773c9b2c6daef99cd715b133f35031ba8af59
2026-12-03 09:18:08 UTC  CROP  P36 P36_c07.jpg scan_box=270,563,335,796 size=195x700 on=page.jpg
2026-12-03 09:25:26 UTC  APPLY  places=28 changed=6 page_sha256=78ac29eab6dfaede22217a33d43153a987d8af1ad4cf128c122070858c0f6278 answers_sha256=143608becdde7450185903721f711fc6dcc1169ff041af1f4a221a58a4e9148e unknown_commands=0
2026-12-03 09:25:26 UTC  DONE  all conditions hold
2026-12-03 09:29:23 UTC  DONE  all conditions hold
```
