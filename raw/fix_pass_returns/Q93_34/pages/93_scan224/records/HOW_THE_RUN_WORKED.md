# How the run worked: Q93_34_93_224

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_34_93_224

Page: cote 93, scan 224. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:06 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=21
2026-12-02 12:43:33 UTC  CROP  P01 P01_c01.jpg scan_box=361,92,473,155 size=700x394
2026-12-02 12:43:33 UTC  CROP  P02 P02_c01.jpg scan_box=619,71,948,178 size=700x228
2026-12-02 12:43:34 UTC  CROP  P02 P02_c02.jpg scan_box=981,77,1263,167 size=700x223
2026-12-02 12:43:34 UTC  CROP  P04 P04_c01.jpg scan_box=896,274,1044,349 size=700x355
2026-12-02 12:43:34 UTC  CROP  P05 P05_c01.jpg scan_box=1214,248,1330,343 size=700x573
2026-12-02 12:43:34 UTC  CROP  P07 P07_c01.jpg scan_box=942,372,1035,465 size=700x700
2026-12-02 12:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=794,475,1001,575 size=700x338
2026-12-02 12:43:35 UTC  CROP  P09 P09_c01.jpg scan_box=538,715,987,819 size=700x162
2026-12-02 12:43:35 UTC  CROP  P12 P12_c01.jpg scan_box=801,971,1046,1058 size=700x249
2026-12-02 12:43:35 UTC  CROP  P13 P13_c01.jpg scan_box=1150,1009,1283,1094 size=700x447
2026-12-02 12:43:35 UTC  CROP  P14 P14_c01.jpg scan_box=249,1149,913,1294 size=700x153
2026-12-02 12:43:36 UTC  CROP  P18 P18_c01.jpg scan_box=232,1275,939,1418 size=700x142
2026-12-02 12:43:36 UTC  CROP  P19 P19_c01.jpg scan_box=537,1387,1244,1522 size=700x134
2026-12-02 12:43:36 UTC  CROP  P19 P19_c02.jpg scan_box=803,1511,1588,1675 size=700x146 on=G03
2026-12-02 12:43:36 UTC  CROP  P19 P19_c03.jpg scan_box=612,1685,1089,1798 size=700x166
2026-12-02 12:43:36 UTC  CROP  P20 P20_c01.jpg scan_box=342,1963,448,2046 size=700x548
2026-12-02 12:43:37 UTC  CROP  P20 P20_c02.jpg scan_box=756,1926,954,2040 size=700x403
2026-12-02 12:43:37 UTC  CROP  P20 P20_c03.jpg scan_box=1047,1920,1160,1998 size=700x483
2026-12-02 12:43:37 UTC  CROP  P21 P21_c01.jpg scan_box=609,2054,859,2140 size=700x241
2026-12-02 12:43:37 UTC  CROP  P22 P22_c01.jpg scan_box=22,210,363,554 size=694x700 on=page.jpg
2026-12-02 12:45:51 UTC  READINGS  places=17 letters=34 seen_sha256=3c94fbac4bc21f026c32d2d7161aee4e042c1b6036a423960714cf4666e09cd6
2026-12-02 12:47:59 UTC  CROP  P22 P22_c02.jpg scan_box=106,355,271,485 size=700x552 on=page.jpg
2026-12-02 12:47:59 UTC  CROP  X01 X01_c01.jpg scan_box=1228,1111,1360,1224 size=700x599 on=G03
2026-12-02 12:49:49 UTC  APPLY  places=17 changed=6 page_sha256=5b9c7a6e9a85ff31038d87e9d0a22ef3a267dc1854c1cf5af6c14cd5e1e54812 answers_sha256=400d58b5256256bfc5efb014566242695f52ff631ffd28d1eebebae21a1d7a6a unknown_commands=0
2026-12-02 12:49:49 UTC  DONE  all conditions hold
2026-12-02 12:59:29 UTC  APPLY  places=17 changed=6 page_sha256=5b9c7a6e9a85ff31038d87e9d0a22ef3a267dc1854c1cf5af6c14cd5e1e54812 answers_sha256=d9c8660e25abecc12b7d66d8c62b9152513aca9a62a05387e640f71cb3467855 unknown_commands=0
2026-12-02 12:59:29 UTC  DONE  all conditions hold
2026-12-02 13:01:24 UTC  DONE  all conditions hold
```
