# How the run worked: Q158_05_158_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_05_158_025

Page: cote 158, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 22 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:46 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=33
2026-12-02 11:45:49 UTC  CROP  P01 P01_c01.jpg scan_box=771,206,1128,350 size=700x282
2026-12-02 11:45:49 UTC  CROP  P02 P02_c01.jpg scan_box=456,535,885,684 size=700x243
2026-12-02 11:45:49 UTC  CROP  P04 P04_c01.jpg scan_box=721,691,920,871 size=700x633
2026-12-02 11:45:49 UTC  CROP  P05 P05_c01.jpg scan_box=1215,660,1636,768 size=700x180
2026-12-02 11:45:49 UTC  CROP  P06 P06_c01.jpg scan_box=274,975,428,1112 size=700x623
2026-12-02 11:45:50 UTC  CROP  P07 P07_c01.jpg scan_box=681,842,1477,951 size=700x96
2026-12-02 11:45:50 UTC  CROP  P08 P08_c01.jpg scan_box=752,869,1067,1032 size=700x362 on=G02
2026-12-02 11:45:50 UTC  CROP  P09 P09_c01.jpg scan_box=899,956,1660,1083 size=700x117 on=G02
2026-12-02 11:45:50 UTC  CROP  P10 P10_c01.jpg scan_box=1168,1021,1562,1102 size=700x144 on=G02
2026-12-02 11:45:51 UTC  CROP  P11 P11_c01.jpg scan_box=294,1111,789,1264 size=700x216
2026-12-02 11:45:51 UTC  CROP  P12 P12_c01.jpg scan_box=1297,1100,1567,1187 size=700x226
2026-12-02 11:45:51 UTC  CROP  P13 P13_c01.jpg scan_box=650,1215,1000,1353 size=700x276
2026-12-02 11:45:51 UTC  CROP  P14 P14_c01.jpg scan_box=1205,1150,1608,1251 size=700x175
2026-12-02 11:45:52 UTC  CROP  P15 P15_c01.jpg scan_box=573,1305,1057,1438 size=700x192
2026-12-02 11:45:52 UTC  CROP  P16 P16_c01.jpg scan_box=297,1481,1172,1672 size=700x153
2026-12-02 11:45:52 UTC  CROP  P18 P18_c01.jpg scan_box=314,1799,567,1905 size=700x293
2026-12-02 11:45:52 UTC  CROP  P21 P21_c01.jpg scan_box=807,1860,1176,2014 size=700x292 on=G03
2026-12-02 11:45:53 UTC  CROP  P22 P22_c01.jpg scan_box=252,2153,561,2293 size=700x317 on=G04
2026-12-02 11:45:53 UTC  CROP  P34 P34_c01.jpg scan_box=179,255,368,412 size=700x581 on=page.jpg
2026-12-02 11:47:33 UTC  CROP  P23 P23_c01.jpg scan_box=1029,2162,1606,2235 size=700x89
2026-12-02 11:47:33 UTC  CROP  P24 P24_c01.jpg scan_box=1102,2107,1534,2174 size=700x109
2026-12-02 11:47:33 UTC  CROP  P25 P25_c01.jpg scan_box=1124,1979,1523,2055 size=700x133
2026-12-02 11:47:34 UTC  CROP  P26 P26_c01.jpg scan_box=1200,1944,1440,2008 size=700x187
2026-12-02 11:47:34 UTC  CROP  P27 P27_c01.jpg scan_box=1080,1821,1442,1892 size=700x137
2026-12-02 11:47:34 UTC  CROP  P28 P28_c01.jpg scan_box=1126,1754,1605,1818 size=700x94
2026-12-02 11:47:34 UTC  CROP  P29 P29_c01.jpg scan_box=662,2159,873,2220 size=700x202
2026-12-02 11:47:34 UTC  CROP  P30 P30_c01.jpg scan_box=371,1998,761,2054 size=700x101
2026-12-02 11:47:34 UTC  CROP  P31 P31_c01.jpg scan_box=241,1972,860,2013 size=700x46
2026-12-02 11:47:35 UTC  CROP  P32 P32_c01.jpg scan_box=240,1930,859,1978 size=700x54
2026-12-02 11:47:35 UTC  CROP  P33 P33_c01.jpg scan_box=769,1776,870,1837 size=700x423 on=G03
2026-12-02 11:50:00 UTC  READINGS  places=31 letters=62 seen_sha256=916bcb13f0724ed4972546778ebf3a70a58a762e866fe105ddeecd6c31402a4a
2026-12-02 11:53:01 UTC  CROP  P34 P34_c02.jpg scan_box=729,2026,1011,2134 size=700x268 on=G04
2026-12-02 11:53:02 UTC  CROP  P10 P10_c02.jpg scan_box=1210,993,1543,1092 size=700x208 on=G02
2026-12-02 11:56:35 UTC  CROP  P15 P15_c02.jpg scan_box=983,1232,1420,1311 size=700x127 on=G02
2026-12-02 11:57:00 UTC  APPLY  places=31 changed=8 page_sha256=b2a7a999c56203f05a0c210add848002ba2d23dacc16f0dc3164df37bec788e8 answers_sha256=3c55d756a8fa9add06c744cc1b4b4de38e5ac29bd29cce3eda4767c7446fe02f unknown_commands=0
2026-12-02 11:57:00 UTC  DONE  all conditions hold
2026-12-02 12:23:13 UTC  DONE  all conditions hold
```
