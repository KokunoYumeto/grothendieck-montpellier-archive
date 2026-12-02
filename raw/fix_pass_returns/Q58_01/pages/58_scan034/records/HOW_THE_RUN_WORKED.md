# How the run worked: Q58_01_58_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_01_58_034

Page: cote 58, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:49 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=28
2026-12-02 09:28:20 UTC  CROP  P01 P01_c01.jpg scan_box=372,51,929,161 size=700x138
2026-12-02 09:28:20 UTC  CROP  P03 P03_c01.jpg scan_box=277,166,502,244 size=700x243
2026-12-02 09:28:21 UTC  CROP  P06 P06_c01.jpg scan_box=306,461,492,571 size=700x414
2026-12-02 09:28:21 UTC  CROP  P07 P07_c01.jpg scan_box=1109,453,1400,543 size=700x216
2026-12-02 09:28:21 UTC  CROP  P08 P08_c01.jpg scan_box=1430,453,1669,535 size=700x240
2026-12-02 09:28:21 UTC  CROP  P09 P09_c01.jpg scan_box=352,830,486,909 size=700x413
2026-12-02 09:28:21 UTC  CROP  P10 P10_c01.jpg scan_box=343,873,994,971 size=700x105
2026-12-02 09:28:21 UTC  CROP  P10 P10_c02.jpg scan_box=946,823,1634,956 size=700x135
2026-12-02 09:28:22 UTC  CROP  P12 P12_c01.jpg scan_box=994,933,1252,1013 size=700x217
2026-12-02 09:28:22 UTC  CROP  P13 P13_c01.jpg scan_box=1171,1001,1486,1080 size=700x176
2026-12-02 09:28:22 UTC  CROP  P14 P14_c01.jpg scan_box=820,1082,1075,1181 size=700x272
2026-12-02 09:28:22 UTC  CROP  P18 P18_c01.jpg scan_box=1485,1313,1663,1423 size=700x433
2026-12-02 09:28:22 UTC  CROP  P21 P21_c01.jpg scan_box=418,1562,542,1638 size=700x429
2026-12-02 09:28:22 UTC  CROP  P24 P24_c01.jpg scan_box=1230,1610,1659,1702 size=700x150
2026-12-02 09:28:23 UTC  CROP  P25 P25_c01.jpg scan_box=667,1731,1005,1818 size=700x180
2026-12-02 09:28:23 UTC  CROP  P25 P25_c02.jpg scan_box=1045,1695,1660,1819 size=700x141
2026-12-02 09:28:23 UTC  CROP  P26 P26_c01.jpg scan_box=440,1818,1052,1989 size=700x196
2026-12-02 09:28:23 UTC  CROP  P27 P27_c01.jpg scan_box=450,2046,746,2135 size=700x210
2026-12-02 09:28:23 UTC  CROP  P28 P28_c01.jpg scan_box=1125,2047,1222,2097 size=700x361
2026-12-02 09:28:23 UTC  CROP  P29 P29_c01.jpg scan_box=19,1432,461,1977 size=568x700 on=page.jpg
2026-12-02 09:29:26 UTC  CROP  P29 P29_c02.jpg scan_box=182,1595,549,1771 size=700x336 on=page.jpg
2026-12-02 09:30:14 UTC  READINGS  places=18 letters=36 seen_sha256=e358f2fe4296d48f6e10c379b887e3922822e5538ce762e51b47dfbf242fcc1c
2026-12-02 09:33:08 UTC  CROP  X01 X01_c01.jpg scan_box=1114,639,1340,714 size=700x232 on=G02
2026-12-02 09:33:08 UTC  CROP  X02 X02_c01.jpg scan_box=718,830,893,894 size=700x256 on=G02
2026-12-02 09:34:41 UTC  APPLY  places=18 changed=10 page_sha256=8cd1613c67b0b5b52ad4995470385e6019a4a0d819d48a3065103689d6ed7e8c answers_sha256=2a0b0c40a1a321dd95f6bc4d9cff42ed89e1ba7a37334cc96953adc402353071 unknown_commands=0
2026-12-02 09:34:41 UTC  DONE  all conditions hold
2026-12-02 09:54:07 UTC  DONE  all conditions hold
```
