# How the run worked: Q128_05_128_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_05_128_025

Page: cote 128, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:49 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=26
2026-12-02 11:44:14 UTC  CROP  P01 P01_c01.jpg scan_box=256,47,449,123 size=700x276
2026-12-02 11:44:14 UTC  CROP  P03 P03_c01.jpg scan_box=611,185,932,276 size=700x198
2026-12-02 11:44:14 UTC  CROP  P04 P04_c01.jpg scan_box=651,319,936,401 size=700x201
2026-12-02 11:44:14 UTC  CROP  P06 P06_c01.jpg scan_box=1093,456,1285,532 size=700x277
2026-12-02 11:44:15 UTC  CROP  P08 P08_c01.jpg scan_box=995,558,1221,639 size=700x251
2026-12-02 11:44:15 UTC  CROP  P09 P09_c01.jpg scan_box=1480,555,1560,629 size=700x648
2026-12-02 11:44:15 UTC  CROP  P09 P09_c02.jpg scan_box=295,686,693,777 size=700x160
2026-12-02 11:44:15 UTC  CROP  P10 P10_c01.jpg scan_box=1339,771,1464,831 size=700x336
2026-12-02 11:44:15 UTC  CROP  P11 P11_c01.jpg scan_box=261,891,546,964 size=700x179
2026-12-02 11:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=1010,863,1199,939 size=700x281
2026-12-02 11:44:16 UTC  CROP  P15 P15_c01.jpg scan_box=1007,983,1102,1044 size=700x449
2026-12-02 11:44:16 UTC  CROP  P16 P16_c01.jpg scan_box=1325,976,1428,1051 size=700x510
2026-12-02 11:44:16 UTC  CROP  P17 P17_c01.jpg scan_box=1447,971,1613,1063 size=700x388
2026-12-02 11:44:16 UTC  CROP  P18 P18_c01.jpg scan_box=642,1072,999,1146 size=700x145
2026-12-02 11:44:16 UTC  CROP  P19 P19_c01.jpg scan_box=1012,1079,1265,1143 size=700x177
2026-12-02 11:44:17 UTC  CROP  P20 P20_c01.jpg scan_box=1133,1220,1352,1331 size=700x355
2026-12-02 11:44:17 UTC  CROP  P21 P21_c01.jpg scan_box=352,1344,741,1439 size=700x171
2026-12-02 11:44:17 UTC  CROP  P22 P22_c01.jpg scan_box=529,1320,699,1386 size=700x272
2026-12-02 11:44:17 UTC  CROP  P23 P23_c01.jpg scan_box=1402,1405,1648,1482 size=700x219
2026-12-02 11:44:17 UTC  CROP  P24 P24_c01.jpg scan_box=949,1493,1467,1575 size=700x111
2026-12-02 11:44:17 UTC  CROP  P25 P25_c01.jpg scan_box=874,1651,1226,1743 size=700x183
2026-12-02 11:44:18 UTC  CROP  P26 P26_c01.jpg scan_box=468,1776,559,1843 size=700x515
2026-12-02 11:46:28 UTC  READINGS  places=21 letters=42 seen_sha256=4d5129acf1fcac1e8a2219cf455c676feae911afec66ab21544b1ff0386870f7
2026-12-02 11:48:21 UTC  CROP  P12 P12_c02.jpg scan_box=1010,858,1193,962 size=700x398
2026-12-02 11:48:21 UTC  CROP  X01 X01_c01.jpg scan_box=634,1428,803,1495 size=700x278 on=G03
2026-12-02 11:49:09 UTC  CROP  P13 P13_c01.jpg scan_box=1390,832,1521,914 size=700x438 on=G02
2026-12-02 11:51:18 UTC  APPLY  places=21 changed=6 page_sha256=564e923a86378dcdfd2bc33e266b921153d2d340fc31583a3732247ad85ebd82 answers_sha256=55171eefb7a140f7cc9fd6647ed0a17402229c1e1df33d607a2cb134a8fd8f05 unknown_commands=0
2026-12-02 11:51:18 UTC  DONE  all conditions hold
2026-12-02 12:10:23 UTC  DONE  all conditions hold
```
