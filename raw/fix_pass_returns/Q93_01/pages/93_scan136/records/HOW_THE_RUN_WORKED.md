# How the run worked: Q93_01_93_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_01_93_136

Page: cote 93, scan 136. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:21 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=36
2026-12-02 08:36:20 UTC  CROP  P01 P01_c01.jpg scan_box=1058,48,1158,118 size=700x490
2026-12-02 08:36:21 UTC  CROP  P03 P03_c01.jpg scan_box=261,245,443,336 size=700x350
2026-12-02 08:36:21 UTC  CROP  P10 P10_c01.jpg scan_box=981,539,1547,604 size=700x80 on=page.jpg
2026-12-02 08:36:21 UTC  CROP  P12 P12_c01.jpg scan_box=569,647,744,737 size=700x360
2026-12-02 08:36:21 UTC  CROP  P14 P14_c01.jpg scan_box=699,792,962,852 size=700x160
2026-12-02 08:36:21 UTC  CROP  P17 P17_c01.jpg scan_box=293,848,634,918 size=700x144
2026-12-02 08:36:22 UTC  CROP  P18 P18_c01.jpg scan_box=641,839,862,923 size=700x266
2026-12-02 08:36:22 UTC  CROP  P20 P20_c01.jpg scan_box=624,927,1116,1013 size=700x122 on=G02
2026-12-02 08:36:22 UTC  CROP  P23 P23_c01.jpg scan_box=1107,1203,1359,1302 size=700x275 on=G03
2026-12-02 08:36:22 UTC  CROP  P23 P23_c02.jpg scan_box=1122,1304,1335,1422 size=700x388 on=G03
2026-12-02 08:36:23 UTC  CROP  P25 P25_c01.jpg scan_box=1081,1576,1375,1741 size=700x393
2026-12-02 08:36:23 UTC  CROP  P27 P27_c01.jpg scan_box=120,1672,494,1794 size=700x228
2026-12-02 08:36:23 UTC  CROP  P30 P30_c01.jpg scan_box=311,1839,447,1881 size=700x216
2026-12-02 08:36:23 UTC  CROP  P32 P32_c01.jpg scan_box=773,1920,1036,2119 size=700x530
2026-12-02 08:36:23 UTC  CROP  P32 P32_c02.jpg scan_box=1097,1930,1499,2071 size=700x246
2026-12-02 08:36:23 UTC  CROP  P33 P33_c01.jpg scan_box=459,2084,605,2160 size=700x364
2026-12-02 08:36:23 UTC  CROP  P34 P34_c01.jpg scan_box=510,2166,888,2210 size=700x81
2026-12-02 08:36:24 UTC  CROP  P35 P35_c01.jpg scan_box=1016,2121,1115,2178 size=700x403
2026-12-02 08:36:24 UTC  CROP  P36 P36_c01.jpg scan_box=1179,2125,1461,2206 size=700x201
2026-12-02 08:37:32 UTC  READINGS  places=24 letters=47 seen_sha256=0112c2fbd738761d595610057c6c32e54c645518fc4bdeea89db4f73ee92be20
2026-12-02 08:38:22 UTC  CROP  P03 P03_c02.jpg scan_box=1101,192,1258,258 size=700x294
2026-12-02 08:38:22 UTC  CROP  P37 P37_c01.jpg scan_box=205,2087,452,2172 size=700x241 on=G06
2026-12-02 08:38:22 UTC  CROP  P38 P38_c01.jpg scan_box=120,1672,495,1792 size=700x224 on=G05
2026-12-02 08:38:22 UTC  CROP  X01 X01_c01.jpg scan_box=1016,2118,1460,2207 size=700x140 on=G06
2026-12-02 08:38:22 UTC  CROP  P33 P33_c02.jpg scan_box=444,2111,564,2202 size=700x531 on=G06
2026-12-02 08:38:23 UTC  CROP  P32 P32_c03.jpg scan_box=445,2005,645,2112 size=700x374 on=G06
2026-12-02 08:38:23 UTC  CROP  P06 P06_c01.jpg scan_box=1125,326,1368,387 size=700x176 on=G01
2026-12-02 08:38:23 UTC  CROP  P13 P13_c01.jpg scan_box=766,737,949,786 size=700x187
2026-12-02 08:44:57 UTC  CROP  X02 X02_c01.jpg scan_box=773,2154,987,2197 size=700x141 on=G06
2026-12-02 08:47:22 UTC  APPLY  places=24 changed=8 page_sha256=3cc77f13a68efb8d7996356ad5e451c09f0ebf5a0cbd4e420d0ab64877a463ae answers_sha256=b3045524afc3fbeaf682a3e9d66103337f11bb35b488d0c7532460a69fd99e64 unknown_commands=0
2026-12-02 08:47:22 UTC  DONE  all conditions hold
2026-12-02 09:51:46 UTC  DONE  all conditions hold
```
