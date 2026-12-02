# How the run worked: Q84_14_84_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_14_84_154

Page: cote 84, scan 154. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 14 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:47 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=23
2026-12-02 12:08:49 UTC  CROP  P01 P01_c01.jpg scan_box=234,44,461,129 size=700x262
2026-12-02 12:08:50 UTC  CROP  P04 P04_c01.jpg scan_box=719,34,905,131 size=700x365
2026-12-02 12:08:50 UTC  CROP  P06 P06_c01.jpg scan_box=1147,42,1366,127 size=700x272
2026-12-02 12:08:50 UTC  CROP  P07 P07_c01.jpg scan_box=317,190,619,361 size=700x396
2026-12-02 12:08:50 UTC  CROP  P07 P07_c02.jpg scan_box=329,489,532,593 size=700x359
2026-12-02 12:08:50 UTC  CROP  P07 P07_c03.jpg scan_box=629,346,935,463 size=700x268
2026-12-02 12:08:50 UTC  CROP  P09 P09_c01.jpg scan_box=255,695,786,816 size=700x160 on=G03
2026-12-02 12:08:51 UTC  CROP  P10 P10_c01.jpg scan_box=569,828,644,909 size=648x700 on=G03
2026-12-02 12:08:51 UTC  CROP  P11 P11_c01.jpg scan_box=1004,996,1439,1317 size=700x517
2026-12-02 12:08:51 UTC  CROP  P11 P11_c02.jpg scan_box=428,984,984,1112 size=700x161
2026-12-02 12:08:51 UTC  CROP  P11 P11_c03.jpg scan_box=96,1322,314,1434 size=700x360 on=G04
2026-12-02 12:08:51 UTC  CROP  P12 P12_c01.jpg scan_box=293,1515,498,1614 size=700x338
2026-12-02 12:08:52 UTC  CROP  P13 P13_c01.jpg scan_box=782,1453,1317,1563 size=700x144
2026-12-02 12:08:52 UTC  CROP  P13 P13_c02.jpg scan_box=1352,1412,1648,1538 size=700x298
2026-12-02 12:08:52 UTC  CROP  P14 P14_c01.jpg scan_box=832,1584,1070,1672 size=700x259
2026-12-02 12:08:52 UTC  CROP  P15 P15_c01.jpg scan_box=1236,1546,1648,1660 size=700x194
2026-12-02 12:08:52 UTC  CROP  P16 P16_c01.jpg scan_box=666,1689,828,1787 size=700x423
2026-12-02 12:08:52 UTC  CROP  P18 P18_c01.jpg scan_box=1178,1662,1324,1741 size=700x379
2026-12-02 12:09:45 UTC  CROP  P20 P20_c01.jpg scan_box=408,1809,704,1933 size=700x293
2026-12-02 12:09:45 UTC  CROP  P21 P21_c01.jpg scan_box=405,1916,965,2090 size=700x218
2026-12-02 12:09:45 UTC  CROP  P21 P21_c02.jpg scan_box=1018,1895,1177,1982 size=700x383
2026-12-02 12:09:45 UTC  CROP  P22 P22_c01.jpg scan_box=389,2136,583,2205 size=700x249
2026-12-02 12:09:46 UTC  CROP  P23 P23_c01.jpg scan_box=910,2087,1146,2168 size=700x240
2026-12-02 12:09:46 UTC  CROP  P24 P24_c01.jpg scan_box=1249,2084,1629,2158 size=700x136
2026-12-02 12:09:46 UTC  CROP  P25 P25_c01.jpg scan_box=307,2198,432,2296 size=700x549
2026-12-02 12:09:46 UTC  CROP  P26 P26_c01.jpg scan_box=651,2167,1018,2268 size=700x193
2026-12-02 12:09:46 UTC  CROP  P26 P26_c02.jpg scan_box=1013,2161,1349,2251 size=700x188
2026-12-02 12:09:46 UTC  CROP  P27 P27_c01.jpg scan_box=1450,2158,1662,2238 size=700x264
2026-12-02 12:09:47 UTC  CROP  P27 P27_c02.jpg scan_box=214,2266,671,2343 size=700x118
2026-12-02 12:09:47 UTC  CROP  P28 P28_c01.jpg scan_box=671,2252,1214,2332 size=700x103
2026-12-02 12:11:58 UTC  READINGS  places=25 letters=45 seen_sha256=4a4e259d2e46a211a3f50baa264b54d6fe4e438c05fbe42924ce8ba8e324ed20
2026-12-02 12:15:53 UTC  CROP  P07 P07_c04.jpg scan_box=554,507,707,611 size=700x476 on=G02
2026-12-02 12:19:31 UTC  APPLY  places=25 changed=20 page_sha256=429ede344461ec8dac8ee97a49dec7c89514d1410c5e14e5c0befe55d76e94a6 answers_sha256=b7a674aef33eb9fde93692759b1f961e020d6c21d771d1ab5197840a4199f1ee unknown_commands=0
2026-12-02 12:19:31 UTC  DONE  all conditions hold
2026-12-02 12:22:37 UTC  APPLY  places=25 changed=22 page_sha256=7e087eddffea817514706fc7f6cdc2b76c404cd5d3ac0d5b82df0422f440058b answers_sha256=b7a674aef33eb9fde93692759b1f961e020d6c21d771d1ab5197840a4199f1ee unknown_commands=0
2026-12-02 12:22:37 UTC  DONE  all conditions hold
2026-12-02 12:23:31 UTC  DONE  all conditions hold
```
