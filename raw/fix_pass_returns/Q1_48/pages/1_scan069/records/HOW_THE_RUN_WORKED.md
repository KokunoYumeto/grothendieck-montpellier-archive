# How the run worked: Q1_48_1_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_48_1_069

Page: cote 1, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 9 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 9 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:11 UTC  PLACES  places=22 pictures=7 his=8 placed_by_map=17
2026-12-02 08:38:17 UTC  CROP  P01 P01_c01.jpg scan_box=179,61,862,225 size=700x168 on=page.jpg
2026-12-02 08:38:17 UTC  CROP  P02 P02_c01.jpg scan_box=629,232,1316,359 size=700x129 on=page.jpg
2026-12-02 08:38:18 UTC  CROP  P03 P03_c01.jpg scan_box=179,423,797,531 size=700x122 on=page.jpg
2026-12-02 08:38:18 UTC  CROP  P04 P04_c01.jpg scan_box=774,427,1396,542 size=700x129 on=page.jpg
2026-12-02 08:38:18 UTC  CROP  P19 P19_c01.jpg scan_box=15,11,133,412 size=206x700 on=page.jpg
2026-12-02 08:38:18 UTC  CROP  P20 P20_c01.jpg scan_box=34,954,244,1416 size=318x700 on=page.jpg
2026-12-02 08:38:19 UTC  CROP  P21 P21_c01.jpg scan_box=72,645,259,1065 size=312x700 on=page.jpg
2026-12-02 08:38:19 UTC  CROP  P22 P22_c01.jpg scan_box=99,1351,324,1855 size=312x700 on=page.jpg
2026-12-02 08:38:19 UTC  CROP  P23 P23_c01.jpg scan_box=41,1847,358,2160 size=700x691 on=page.jpg
2026-12-02 08:39:23 UTC  CROP  P01 P01_c02.jpg scan_box=812,125,1003,237 size=700x410 on=page.jpg
2026-12-02 08:39:24 UTC  CROP  P05 P05_c01.jpg scan_box=1202,793,1607,860 size=700x116
2026-12-02 08:39:24 UTC  CROP  P06 P06_c01.jpg scan_box=975,898,1150,988 size=700x360
2026-12-02 08:39:24 UTC  CROP  P07 P07_c01.jpg scan_box=840,982,1360,1056 size=700x100
2026-12-02 08:39:24 UTC  CROP  P08 P08_c01.jpg scan_box=620,1389,892,1467 size=700x201
2026-12-02 08:39:25 UTC  CROP  P08 P08_c02.jpg scan_box=890,1389,1159,1472 size=700x216
2026-12-02 08:39:25 UTC  CROP  P09 P09_c01.jpg scan_box=981,1446,1409,1520 size=700x121
2026-12-02 08:39:25 UTC  CROP  P10 P10_c01.jpg scan_box=759,1494,1378,1565 size=700x80
2026-12-02 08:39:25 UTC  CROP  P11 P11_c01.jpg scan_box=357,1646,464,1727 size=700x530
2026-12-02 08:39:25 UTC  CROP  P12 P12_c01.jpg scan_box=446,1640,628,1730 size=700x346
2026-12-02 08:39:25 UTC  CROP  P13 P13_c01.jpg scan_box=769,1653,988,1724 size=700x227
2026-12-02 08:39:26 UTC  CROP  P14 P14_c01.jpg scan_box=1158,1638,1355,1719 size=700x288
2026-12-02 08:39:26 UTC  CROP  P15 P15_c01.jpg scan_box=1386,1649,1497,1714 size=700x410
2026-12-02 08:39:26 UTC  CROP  P16 P16_c01.jpg scan_box=682,1732,1040,1834 size=700x199
2026-12-02 08:39:26 UTC  CROP  P17 P17_c01.jpg scan_box=859,2021,1390,2131 size=700x145
2026-12-02 08:41:01 UTC  READINGS  places=22 letters=43 seen_sha256=0ffd4bb59ebb507cb739c519731b4687836a0dc6c2344523dd3c3fb3229ccb03
2026-12-02 08:43:29 UTC  CROP  X01 X01_c01.jpg scan_box=1018,267,1647,374 size=700x119 on=page.jpg
2026-12-02 08:43:30 UTC  CROP  X02 X02_c01.jpg scan_box=935,1436,1472,1510 size=700x96 on=G05
2026-12-02 08:43:30 UTC  CROP  X03 X03_c01.jpg scan_box=1348,501,1644,577 size=700x180 on=G02
2026-12-02 08:45:36 UTC  APPLY  places=22 changed=11 page_sha256=8755b3f64952c31bfc920f2d5c6b81fd2b2e59ec7e93fc3f435fa1e11765086b answers_sha256=c9335782e3fed877f0176617ff60d34bc33d6d350d320638e46625317f6d2bb9 unknown_commands=0
2026-12-02 08:45:36 UTC  DONE  all conditions hold
2026-12-02 08:53:30 UTC  DONE  all conditions hold
2026-12-02 08:55:36 UTC  DONE  all conditions hold
```
