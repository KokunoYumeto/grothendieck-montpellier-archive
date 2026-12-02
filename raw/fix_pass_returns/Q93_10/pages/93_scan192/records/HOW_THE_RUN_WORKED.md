# How the run worked: Q93_10_93_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_10_93_192

Page: cote 93, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 21 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:06 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=35
2026-12-02 08:21:20 UTC  CROP  P01 P01_c01.jpg scan_box=1271,100,1385,159 size=700x362
2026-12-02 08:21:20 UTC  CROP  P02 P02_c01.jpg scan_box=1100,241,1460,296 size=700x107
2026-12-02 08:21:20 UTC  CROP  P04 P04_c01.jpg scan_box=1433,328,1623,390 size=700x228
2026-12-02 08:21:20 UTC  CROP  P06 P06_c01.jpg scan_box=367,592,609,673 size=700x234
2026-12-02 08:21:21 UTC  CROP  P08 P08_c01.jpg scan_box=1286,662,1361,740 size=673x700
2026-12-02 08:21:21 UTC  CROP  P09 P09_c01.jpg scan_box=312,758,494,865 size=700x412
2026-12-02 08:21:21 UTC  CROP  P10 P10_c01.jpg scan_box=810,779,915,841 size=700x413
2026-12-02 08:21:21 UTC  CROP  P13 P13_c01.jpg scan_box=812,935,986,1009 size=700x298
2026-12-02 08:21:21 UTC  CROP  P16 P16_c01.jpg scan_box=714,1013,1099,1103 size=700x164
2026-12-02 08:21:22 UTC  CROP  P18 P18_c01.jpg scan_box=839,1098,1318,1191 size=700x136
2026-12-02 08:21:22 UTC  CROP  P19 P19_c01.jpg scan_box=1035,1229,1162,1298 size=700x380
2026-12-02 08:21:22 UTC  CROP  P20 P20_c01.jpg scan_box=1405,1160,1659,1247 size=700x240
2026-12-02 08:21:22 UTC  CROP  P21 P21_c01.jpg scan_box=525,1360,605,1421 size=700x534
2026-12-02 08:21:22 UTC  CROP  P22 P22_c01.jpg scan_box=595,1342,1037,1456 size=700x181
2026-12-02 08:21:22 UTC  CROP  P23 P23_c01.jpg scan_box=638,1416,811,1486 size=700x283
2026-12-02 08:21:23 UTC  CROP  P25 P25_c01.jpg scan_box=1328,1351,1534,1439 size=700x299
2026-12-02 08:21:23 UTC  CROP  P26 P26_c01.jpg scan_box=499,1410,1176,1552 size=700x147
2026-12-02 08:21:23 UTC  CROP  P27 P27_c01.jpg scan_box=777,1505,919,1567 size=700x306
2026-12-02 08:21:23 UTC  CROP  P28 P28_c01.jpg scan_box=1027,1491,1098,1541 size=700x493
2026-12-02 08:21:23 UTC  CROP  P29 P29_c01.jpg scan_box=468,1562,936,1672 size=700x165
2026-12-02 08:21:23 UTC  CROP  P30 P30_c01.jpg scan_box=962,1575,1440,1640 size=700x95
2026-12-02 08:21:24 UTC  CROP  P31 P31_c01.jpg scan_box=763,1649,1531,1769 size=700x109
2026-12-02 08:21:24 UTC  CROP  P32 P32_c01.jpg scan_box=365,1990,550,2057 size=700x254
2026-12-02 08:21:24 UTC  CROP  P33 P33_c01.jpg scan_box=509,2059,687,2116 size=700x224
2026-12-02 08:21:24 UTC  CROP  P34 P34_c01.jpg scan_box=569,2097,751,2155 size=700x223
2026-12-02 08:21:24 UTC  CROP  P35 P35_c01.jpg scan_box=851,2082,989,2146 size=700x325
2026-12-02 08:21:24 UTC  CROP  P37 P37_c01.jpg scan_box=27,1434,282,1518 size=700x231 on=G04
2026-12-02 08:23:43 UTC  READINGS  places=28 letters=55 seen_sha256=070947b5c2d93adc23d87082d9d8ab5662f9c6122aeb75ee9ee896fe7496a664
2026-12-02 08:26:26 UTC  APPLY  places=28 changed=6 page_sha256=9b5ab53c46b570270993bf3122ee9c173a9c1b5942e3d1baff1c54f17f922402 answers_sha256=9452eec4a193eb00c6ddd4e1c2fb9735f0472c1c5eb6df3e20fa4e0e7d5cbd52 unknown_commands=0
2026-12-02 08:26:26 UTC  DONE  all conditions hold
2026-12-02 09:05:32 UTC  DONE  all conditions hold
```
