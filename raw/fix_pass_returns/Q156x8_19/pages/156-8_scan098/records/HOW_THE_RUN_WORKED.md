# How the run worked: Q156x8_19_156-8_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_19_156-8_098

Page: cote 156-8, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 14:36:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:23:46 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=22
2026-12-03 14:24:35 UTC  CROP  P02 P02_c01.jpg scan_box=230,206,463,290 size=700x252
2026-12-03 14:24:35 UTC  CROP  P03 P03_c01.jpg scan_box=1038,167,1470,225 size=700x94
2026-12-03 14:24:35 UTC  CROP  P04 P04_c01.jpg scan_box=403,326,474,380 size=700x532
2026-12-03 14:24:35 UTC  CROP  P06 P06_c01.jpg scan_box=903,298,1311,364 size=700x113
2026-12-03 14:24:36 UTC  CROP  P07 P07_c01.jpg scan_box=511,399,916,494 size=700x164
2026-12-03 14:24:36 UTC  CROP  P08 P08_c01.jpg scan_box=234,509,738,592 size=700x115
2026-12-03 14:24:36 UTC  CROP  P10 P10_c01.jpg scan_box=1323,858,1631,952 size=700x214
2026-12-03 14:24:36 UTC  CROP  P11 P11_c01.jpg scan_box=482,1064,1035,1168 size=700x132
2026-12-03 14:24:36 UTC  CROP  P11 P11_c02.jpg scan_box=471,1162,1055,1254 size=700x110
2026-12-03 14:24:36 UTC  CROP  P11 P11_c03.jpg scan_box=1390,957,1581,1242 size=469x700
2026-12-03 14:24:36 UTC  CROP  P13 P13_c01.jpg scan_box=268,1545,523,1638 size=700x255
2026-12-03 14:24:37 UTC  CROP  P14 P14_c01.jpg scan_box=554,1638,955,1737 size=700x173
2026-12-03 14:24:37 UTC  CROP  P14 P14_c02.jpg scan_box=1015,1629,1360,1724 size=700x193
2026-12-03 14:24:37 UTC  CROP  P17 P17_c01.jpg scan_box=642,2064,915,2145 size=700x208
2026-12-03 14:24:37 UTC  CROP  P18 P18_c01.jpg scan_box=1104,2043,1334,2134 size=700x277
2026-12-03 14:24:37 UTC  CROP  P19 P19_c01.jpg scan_box=1420,2028,1660,2144 size=700x338
2026-12-03 14:24:37 UTC  CROP  P20 P20_c01.jpg scan_box=564,2153,809,2232 size=700x226
2026-12-03 14:24:37 UTC  CROP  P21 P21_c01.jpg scan_box=605,2218,843,2278 size=700x176
2026-12-03 14:24:38 UTC  CROP  P22 P22_c01.jpg scan_box=1182,2143,1615,2223 size=700x129
2026-12-03 14:24:38 UTC  CROP  P23 P23_c01.jpg scan_box=10,1017,351,1403 size=618x700 on=G03
2026-12-03 14:24:38 UTC  CROP  P24 P24_c01.jpg scan_box=19,1518,635,2089 size=700x649 on=page.jpg
2026-12-03 14:25:57 UTC  READINGS  places=18 letters=35 seen_sha256=6787f676bda4512c255477006b3bfc7d716e8f9ba0840812895ad7d14f1fa2fa
2026-12-03 14:27:21 UTC  CROP  P07 P07_c02.jpg scan_box=925,405,1372,483 size=700x122
2026-12-03 14:28:47 UTC  APPLY  places=18 changed=9 page_sha256=083ce77b6ffa760d26b9ab05090acb19bdc883956a30df196876a3b8f4413b07 answers_sha256=bd4cb95a4519d57c906e64e448f8939f83f65513eb196ffe8bb69ab611a5f15e unknown_commands=0
2026-12-03 14:28:47 UTC  DONE  all conditions hold
2026-12-03 14:36:01 UTC  DONE  all conditions hold
```
