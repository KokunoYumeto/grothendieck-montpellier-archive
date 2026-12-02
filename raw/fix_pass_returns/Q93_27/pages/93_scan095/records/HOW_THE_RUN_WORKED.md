# How the run worked: Q93_27_93_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_27_93_095

Page: cote 93, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:12 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-02 08:40:22 UTC  CROP  P04 P04_c01.jpg scan_box=1137,454,1430,544 size=700x215 on=page.jpg
2026-12-02 08:40:22 UTC  CROP  P05 P05_c01.jpg scan_box=403,824,586,897 size=700x279
2026-12-02 08:40:22 UTC  CROP  P06 P06_c01.jpg scan_box=798,783,995,854 size=700x252
2026-12-02 08:40:22 UTC  CROP  P08 P08_c01.jpg scan_box=487,876,903,959 size=700x140
2026-12-02 08:40:23 UTC  CROP  P08 P08_c02.jpg scan_box=910,860,1149,928 size=700x199
2026-12-02 08:40:23 UTC  CROP  P09 P09_c01.jpg scan_box=346,973,545,1046 size=700x257
2026-12-02 08:40:23 UTC  CROP  P10 P10_c01.jpg scan_box=573,945,876,1014 size=700x159
2026-12-02 08:40:23 UTC  CROP  P12 P12_c01.jpg scan_box=967,1039,1307,1110 size=700x146
2026-12-02 08:40:23 UTC  CROP  P13 P13_c01.jpg scan_box=649,1105,956,1200 size=700x217
2026-12-02 08:40:23 UTC  CROP  P16 P16_c01.jpg scan_box=685,1367,806,1517 size=565x700
2026-12-02 08:40:24 UTC  CROP  P17 P17_c01.jpg scan_box=608,1469,721,1596 size=623x700
2026-12-02 08:40:24 UTC  CROP  P18 P18_c01.jpg scan_box=1141,1484,1265,1599 size=700x649
2026-12-02 08:40:24 UTC  CROP  P19 P19_c01.jpg scan_box=1355,1440,1485,1561 size=700x652
2026-12-02 08:40:24 UTC  CROP  P21 P21_c01.jpg scan_box=1251,1645,1452,1743 size=700x341
2026-12-02 08:40:24 UTC  CROP  P21 P21_c02.jpg scan_box=339,1818,590,1920 size=700x284
2026-12-02 08:41:04 UTC  CROP  P22 P22_c01.jpg scan_box=597,1783,1254,1901 size=700x126
2026-12-02 08:41:04 UTC  CROP  P24 P24_c01.jpg scan_box=784,2039,1374,2118 size=700x94
2026-12-02 08:41:05 UTC  CROP  P24 P24_c02.jpg scan_box=307,2125,642,2212 size=700x182
2026-12-02 08:41:05 UTC  CROP  P25 P25_c01.jpg scan_box=795,2107,1275,2188 size=700x118
2026-12-02 08:41:05 UTC  CROP  P27 P27_c01.jpg scan_box=81,673,314,854 size=700x544 on=G03
2026-12-02 08:41:05 UTC  CROP  P28 P28_c01.jpg scan_box=72,1656,341,2086 size=438x700 on=G04
2026-12-02 08:41:05 UTC  CROP  P28 P28_c02.jpg scan_box=62,1247,347,1677 size=464x700 on=G04
2026-12-02 08:42:07 UTC  READINGS  places=20 letters=38 seen_sha256=26adc816f9b63b5758d27c7d6bc50d26915b808cc73ac2fc42e43097b6cb068d
2026-12-02 08:44:10 UTC  CROP  X01 X01_c01.jpg scan_box=769,2108,1061,2195 size=700x209 on=G05
2026-12-02 08:44:10 UTC  CROP  P28 P28_c03.jpg scan_box=146,1490,302,1825 size=326x700 on=G04
2026-12-02 08:46:03 UTC  APPLY  places=20 changed=14 page_sha256=15c069b90309c08d015e7c406c5e00f2fd1a031be3b2f04e66f7608b3408fc4a answers_sha256=8896e13c90ba59569f0b4e6264a0b3726fb2c673d56dee51c9d214e4563584b4 unknown_commands=0
2026-12-02 08:46:03 UTC  DONE  all conditions hold
2026-12-02 09:03:57 UTC  APPLY  places=20 changed=14 page_sha256=15c069b90309c08d015e7c406c5e00f2fd1a031be3b2f04e66f7608b3408fc4a answers_sha256=b8e329f65e93d26051fbcb4919254165fde48f59b6b8d2dd97f10b1b781e5478 unknown_commands=0
2026-12-02 09:03:57 UTC  DONE  all conditions hold
2026-12-02 09:06:48 UTC  DONE  all conditions hold
```
