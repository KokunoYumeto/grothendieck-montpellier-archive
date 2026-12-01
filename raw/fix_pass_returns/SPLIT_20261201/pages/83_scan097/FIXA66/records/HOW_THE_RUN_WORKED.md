# How the run worked: FIXA66_83_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_097

Page: cote 83, scan 97. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:30:25 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-01 15:30:56 UTC  CROP  P02 P02_c01.jpg scan_box=1281,114,1574,198 size=700x201
2026-12-01 15:30:56 UTC  CROP  P03 P03_c01.jpg scan_box=252,181,581,258 size=700x164
2026-12-01 15:30:56 UTC  CROP  P04 P04_c01.jpg scan_box=737,187,922,262 size=700x284
2026-12-01 15:30:56 UTC  CROP  P05 P05_c01.jpg scan_box=249,298,416,375 size=700x323
2026-12-01 15:30:56 UTC  CROP  P05 P05_c02.jpg scan_box=463,300,830,373 size=700x139
2026-12-01 15:30:57 UTC  CROP  P06 P06_c01.jpg scan_box=652,747,1192,836 size=700x115
2026-12-01 15:30:57 UTC  CROP  P08 P08_c01.jpg scan_box=975,1008,1152,1088 size=700x316
2026-12-01 15:30:57 UTC  CROP  P09 P09_c01.jpg scan_box=565,1140,802,1238 size=700x289
2026-12-01 15:30:57 UTC  CROP  P09 P09_c02.jpg scan_box=992,1079,1612,1201 size=700x138
2026-12-01 15:30:57 UTC  CROP  P09 P09_c03.jpg scan_box=479,1254,1009,1348 size=700x124
2026-12-01 15:30:57 UTC  CROP  P11 P11_c01.jpg scan_box=754,1420,981,1516 size=700x296
2026-12-01 15:30:57 UTC  CROP  P12 P12_c01.jpg scan_box=1158,1414,1468,1514 size=700x226
2026-12-01 15:30:57 UTC  CROP  P13 P13_c01.jpg scan_box=1320,1496,1610,1577 size=700x196
2026-12-01 15:30:57 UTC  CROP  P15 P15_c01.jpg scan_box=592,1987,1201,2081 size=700x108
2026-12-01 15:30:57 UTC  CROP  P16 P16_c01.jpg scan_box=362,2103,952,2193 size=700x107
2026-12-01 15:31:27 UTC  CROP  P06 P06_c02.jpg scan_box=738,755,811,818 size=700x604
2026-12-01 15:31:27 UTC  CROP  P06 P06_c03.jpg scan_box=1108,757,1193,823 size=700x544
2026-12-01 15:31:27 UTC  CROP  P06 P06_c04.jpg scan_box=642,1637,1244,1749 size=700x130 on=page.jpg
2026-12-01 15:31:27 UTC  CROP  P08 P08_c02.jpg scan_box=991,1034,1034,1074 size=700x651
2026-12-01 15:31:27 UTC  CROP  P09 P09_c04.jpg scan_box=722,1150,780,1217 size=606x700
2026-12-01 15:31:27 UTC  CROP  P09 P09_c05.jpg scan_box=1504,1077,1606,1163 size=700x590
2026-12-01 15:31:27 UTC  CROP  P12 P12_c02.jpg scan_box=1290,1424,1377,1515 size=669x700
2026-12-01 15:31:27 UTC  CROP  P15 P15_c02.jpg scan_box=599,2017,893,2081 size=700x152
2026-12-01 15:31:27 UTC  CROP  P15 P15_c03.jpg scan_box=966,1983,1200,2055 size=700x215
2026-12-01 15:31:27 UTC  CROP  P16 P16_c02.jpg scan_box=520,2134,881,2186 size=700x101
2026-12-01 15:31:55 UTC  READINGS  places=12 letters=20 seen_sha256=f09b29f9fbd912fedc210cecca0b92df935dfb3aa11604b29e954c1487113840
2026-12-01 15:32:33 UTC  CROP  P02 P02_c02.jpg scan_box=833,75,1149,166 size=700x202
2026-12-01 15:32:33 UTC  CROP  P06 P06_c05.jpg scan_box=743,755,881,821 size=700x335
2026-12-01 15:32:33 UTC  CROP  P08 P08_c03.jpg scan_box=476,315,583,380 size=700x425 on=G01
2026-12-01 15:32:33 UTC  CROP  P08 P08_c04.jpg scan_box=670,1162,725,1227 size=592x700 on=G03
2026-12-01 15:32:33 UTC  CROP  P09 P09_c06.jpg scan_box=252,300,306,360 size=630x700 on=G01
2026-12-01 15:32:33 UTC  CROP  P15 P15_c04.jpg scan_box=798,2021,884,2071 size=700x407
2026-12-01 15:32:33 UTC  CROP  P16 P16_c03.jpg scan_box=532,2129,682,2177 size=700x224
2026-12-01 15:32:33 UTC  CROP  P16 P16_c04.jpg scan_box=679,2128,878,2175 size=700x165
2026-12-01 15:33:06 UTC  CROP  P09 P09_c07.jpg scan_box=683,1263,1015,1350 size=700x183
2026-12-01 15:33:06 UTC  CROP  P15 P15_c05.jpg scan_box=590,2004,908,2086 size=700x181
2026-12-01 15:33:06 UTC  CROP  P16 P16_c05.jpg scan_box=345,2106,570,2193 size=700x271
2026-12-01 15:34:15 UTC  APPLY  places=12 changed=5 page_sha256=eb0cdf1dabdd8dd0cb824897edd7b29fcc659f8721f9001186ee669add5f99b1 answers_sha256=f66ebe9128c2fefaae3a80c84e609e09ff89564cca569e959c3bcabf1c016798 unknown_commands=0
2026-12-01 15:34:29 UTC  DONE  all conditions hold
2026-12-01 15:43:56 UTC  DONE  all conditions hold
```
