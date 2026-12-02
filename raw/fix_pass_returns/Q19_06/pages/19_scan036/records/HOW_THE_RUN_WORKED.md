# How the run worked: Q19_06_19_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_06_19_036

Page: cote 19, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:56 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=42
2026-12-02 08:46:16 UTC  CROP  P01 P01_c01.jpg scan_box=59,21,155,97 size=700x554
2026-12-02 08:46:16 UTC  CROP  P02 P02_c01.jpg scan_box=259,27,418,86 size=700x260
2026-12-02 08:46:16 UTC  CROP  P03 P03_c01.jpg scan_box=234,64,506,144 size=700x206
2026-12-02 08:46:16 UTC  CROP  P03 P03_c02.jpg scan_box=524,94,924,183 size=700x156
2026-12-02 08:46:16 UTC  CROP  P04 P04_c01.jpg scan_box=208,267,554,339 size=700x146
2026-12-02 08:46:16 UTC  CROP  P05 P05_c01.jpg scan_box=245,371,597,556 size=700x368
2026-12-02 08:46:16 UTC  CROP  P05 P05_c02.jpg scan_box=597,356,1074,549 size=700x283
2026-12-02 08:46:17 UTC  CROP  P06 P06_c01.jpg scan_box=842,623,912,701 size=628x700
2026-12-02 08:46:17 UTC  CROP  P08 P08_c01.jpg scan_box=1114,662,1440,725 size=700x135
2026-12-02 08:46:17 UTC  CROP  P10 P10_c01.jpg scan_box=1259,733,1372,785 size=700x322
2026-12-02 08:46:17 UTC  CROP  P11 P11_c01.jpg scan_box=1378,727,1457,791 size=700x567
2026-12-02 08:46:17 UTC  CROP  P12 P12_c01.jpg scan_box=1458,718,1675,787 size=700x223
2026-12-02 08:46:17 UTC  CROP  P13 P13_c01.jpg scan_box=1391,804,1503,877 size=700x456
2026-12-02 08:46:17 UTC  CROP  P14 P14_c01.jpg scan_box=1509,807,1593,877 size=700x583
2026-12-02 08:46:18 UTC  CROP  P15 P15_c01.jpg scan_box=182,236,673,307 size=700x101 on=G01
2026-12-02 08:46:18 UTC  CROP  P16 P16_c01.jpg scan_box=945,901,1007,963 size=700x700
2026-12-02 08:46:18 UTC  CROP  P17 P17_c01.jpg scan_box=1279,888,1482,949 size=700x210
2026-12-02 08:46:18 UTC  CROP  P18 P18_c01.jpg scan_box=526,952,846,1030 size=700x171
2026-12-02 08:46:18 UTC  CROP  P18 P18_c02.jpg scan_box=1203,935,1661,1004 size=700x105
2026-12-02 08:46:58 UTC  CROP  P15 P15_c02.jpg scan_box=1574,810,1663,869 size=700x464
2026-12-02 08:46:59 UTC  CROP  P22 P22_c01.jpg scan_box=471,1286,620,1333 size=700x221
2026-12-02 08:46:59 UTC  CROP  P24 P24_c01.jpg scan_box=1422,1223,1626,1293 size=700x240
2026-12-02 08:46:59 UTC  CROP  P25 P25_c01.jpg scan_box=320,1291,668,1362 size=700x143
2026-12-02 08:46:59 UTC  CROP  P26 P26_c01.jpg scan_box=319,1368,397,1442 size=700x664
2026-12-02 08:46:59 UTC  CROP  P30 P30_c01.jpg scan_box=1023,1494,1367,1558 size=700x130
2026-12-02 08:46:59 UTC  CROP  P31 P31_c01.jpg scan_box=392,1654,520,1723 size=700x377
2026-12-02 08:46:59 UTC  CROP  P33 P33_c01.jpg scan_box=1339,1623,1503,1702 size=700x337
2026-12-02 08:47:00 UTC  CROP  P34 P34_c01.jpg scan_box=451,1745,674,1809 size=700x201
2026-12-02 08:47:00 UTC  CROP  P36 P36_c01.jpg scan_box=1016,1721,1191,1808 size=700x348
2026-12-02 08:47:00 UTC  CROP  P38 P38_c01.jpg scan_box=350,1827,426,1889 size=700x571
2026-12-02 08:47:00 UTC  CROP  P43 P43_c01.jpg scan_box=1288,93,1406,202 size=700x647 on=G01
2026-12-02 08:47:00 UTC  CROP  P04 P04_c02.jpg scan_box=913,89,1284,217 size=700x242
2026-12-02 08:47:00 UTC  CROP  P18 P18_c03.jpg scan_box=1313,936,1670,997 size=700x120
2026-12-02 08:48:45 UTC  READINGS  places=30 letters=59 seen_sha256=c7db5cc8e923d76a98442dd157ff180b4574dc13a7d73286559753e74e4ae0ad
2026-12-02 08:50:23 UTC  CROP  P07 P07_c01.jpg scan_box=827,613,1155,695 size=700x175
2026-12-02 08:50:24 UTC  CROP  X01 X01_c01.jpg scan_box=1090,1230,1409,1322 size=700x202 on=G03
2026-12-02 08:52:31 UTC  APPLY  places=30 changed=12 page_sha256=7909fc5cd5e72a5103af9223540b7bb5821d4981a0d1e0d0df0eb7c027e48ac0 answers_sha256=5bbe6c56769269c90a1fadbcd5dfb693ec635758d59cae355f2ae39374166b6f unknown_commands=0
2026-12-02 08:52:32 UTC  DONE  all conditions hold
2026-12-02 08:53:56 UTC  DONE  all conditions hold
```
