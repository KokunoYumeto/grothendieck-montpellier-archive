# How the run worked: Q93_13_93_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_13_93_212

Page: cote 93, scan 212. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:21 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=32
2026-12-02 09:12:12 UTC  CROP  P01 P01_c01.jpg scan_box=553,8,1098,127 size=700x153
2026-12-02 09:12:12 UTC  CROP  P01 P01_c02.jpg scan_box=1181,58,1637,191 size=700x204
2026-12-02 09:12:12 UTC  CROP  P02 P02_c01.jpg scan_box=447,175,639,261 size=700x314
2026-12-02 09:12:12 UTC  CROP  P03 P03_c01.jpg scan_box=1166,274,1290,354 size=700x452
2026-12-02 09:12:12 UTC  CROP  P04 P04_c01.jpg scan_box=1424,270,1645,337 size=700x212
2026-12-02 09:12:12 UTC  CROP  P05 P05_c01.jpg scan_box=1168,352,1272,425 size=700x491
2026-12-02 09:12:13 UTC  CROP  P07 P07_c01.jpg scan_box=1343,446,1526,531 size=700x325
2026-12-02 09:12:13 UTC  CROP  P08 P08_c01.jpg scan_box=1531,451,1653,537 size=700x493
2026-12-02 09:12:13 UTC  CROP  P13 P13_c01.jpg scan_box=906,600,1181,716 size=700x295
2026-12-02 09:12:13 UTC  CROP  P13 P13_c02.jpg scan_box=1178,598,1504,716 size=700x253
2026-12-02 09:12:13 UTC  CROP  P15 P15_c01.jpg scan_box=627,723,740,795 size=700x446
2026-12-02 09:12:13 UTC  CROP  P16 P16_c01.jpg scan_box=1058,715,1228,800 size=700x350
2026-12-02 09:12:13 UTC  CROP  P17 P17_c01.jpg scan_box=351,868,897,980 size=700x144
2026-12-02 09:12:13 UTC  CROP  P17 P17_c02.jpg scan_box=894,857,1161,974 size=700x307
2026-12-02 09:12:14 UTC  CROP  P17 P17_c03.jpg scan_box=1164,838,1422,974 size=700x369
2026-12-02 09:12:14 UTC  CROP  P18 P18_c01.jpg scan_box=228,985,311,1057 size=700x607
2026-12-02 09:12:14 UTC  CROP  P19 P19_c01.jpg scan_box=418,1030,856,1142 size=700x179
2026-12-02 09:12:14 UTC  CROP  P19 P19_c02.jpg scan_box=500,1127,678,1203 size=700x299
2026-12-02 09:12:14 UTC  CROP  P19 P19_c03.jpg scan_box=973,994,1303,1127 size=700x282
2026-12-02 09:12:14 UTC  CROP  P21 P21_c01.jpg scan_box=933,1260,1060,1334 size=700x408
2026-12-02 09:12:15 UTC  CROP  P24 P24_c01.jpg scan_box=538,1451,1046,1558 size=700x147
2026-12-02 09:12:15 UTC  CROP  P24 P24_c02.jpg scan_box=682,1558,883,1683 size=700x435
2026-12-02 09:12:15 UTC  CROP  P24 P24_c03.jpg scan_box=1154,1412,1432,1541 size=700x325
2026-12-02 09:12:15 UTC  CROP  P25 P25_c01.jpg scan_box=1231,1675,1446,1751 size=700x247
2026-12-02 09:12:15 UTC  CROP  P26 P26_c01.jpg scan_box=314,1798,928,1875 size=700x88
2026-12-02 09:12:15 UTC  CROP  P27 P27_c01.jpg scan_box=902,1790,1051,1862 size=700x338
2026-12-02 09:12:16 UTC  CROP  P29 P29_c01.jpg scan_box=557,1811,1100,1907 size=700x124
2026-12-02 09:12:16 UTC  CROP  P30 P30_c01.jpg scan_box=858,1854,1083,1995 size=700x439
2026-12-02 09:12:16 UTC  CROP  P30 P30_c02.jpg scan_box=1165,1840,1434,1968 size=700x333
2026-12-02 09:12:16 UTC  CROP  P30 P30_c03.jpg scan_box=1425,1830,1644,1963 size=700x425
2026-12-02 09:12:16 UTC  CROP  P31 P31_c01.jpg scan_box=1002,1972,1117,2019 size=700x286
2026-12-02 09:12:16 UTC  CROP  P32 P32_c01.jpg scan_box=550,2025,964,2116 size=700x154
2026-12-02 09:12:17 UTC  CROP  P32 P32_c02.jpg scan_box=965,2001,1217,2109 size=700x300
2026-12-02 09:14:02 UTC  READINGS  places=26 letters=51 seen_sha256=3743d5aa19d359d095bce07d083a6679514927b051d1d0fc0f4908b3006dd8be
2026-12-02 09:15:44 UTC  CROP  P13 P13_c03.jpg scan_box=1013,606,1139,681 size=700x417
2026-12-02 09:15:44 UTC  CROP  X01 X01_c01.jpg scan_box=727,1978,849,2039 size=700x350 on=G05
2026-12-02 09:18:31 UTC  APPLY  places=26 changed=9 page_sha256=00f24ee25fb621e0de0aa6b6ef54004b9f0e4fc7ba72ffe3fdd23c67998eb28a answers_sha256=02e487e5a0b5724ffa4c136fc57b6620093c5106836a242cd44bee30f56eb80f unknown_commands=0
2026-12-02 09:18:31 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  DONE  all conditions hold
```
