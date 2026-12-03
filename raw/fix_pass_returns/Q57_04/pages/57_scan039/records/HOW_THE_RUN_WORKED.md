# How the run worked: Q57_04_57_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_04_57_039

Page: cote 57, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 12:09:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:03:32 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=25
2026-12-03 12:05:26 UTC  CROP  P01 P01_c01.jpg scan_box=272,50,468,116 size=700x236
2026-12-03 12:05:26 UTC  CROP  P03 P03_c01.jpg scan_box=570,140,891,211 size=700x155
2026-12-03 12:05:26 UTC  CROP  P04 P04_c01.jpg scan_box=796,208,980,303 size=700x361
2026-12-03 12:05:26 UTC  CROP  P05 P05_c01.jpg scan_box=295,289,668,368 size=700x148
2026-12-03 12:05:27 UTC  CROP  P06 P06_c01.jpg scan_box=841,309,988,378 size=700x329
2026-12-03 12:05:27 UTC  CROP  P06 P06_c02.jpg scan_box=1000,310,1575,403 size=700x113
2026-12-03 12:05:27 UTC  CROP  P06 P06_c03.jpg scan_box=305,388,780,465 size=700x113
2026-12-03 12:05:27 UTC  CROP  P07 P07_c01.jpg scan_box=860,510,988,601 size=700x498
2026-12-03 12:05:27 UTC  CROP  P08 P08_c01.jpg scan_box=575,691,1273,780 size=700x89
2026-12-03 12:05:27 UTC  CROP  P09 P09_c01.jpg scan_box=829,825,1043,879 size=700x177
2026-12-03 12:05:27 UTC  CROP  P10 P10_c01.jpg scan_box=334,904,910,964 size=700x73
2026-12-03 12:05:28 UTC  CROP  P11 P11_c01.jpg scan_box=357,996,513,1062 size=700x296
2026-12-03 12:05:28 UTC  CROP  P12 P12_c01.jpg scan_box=597,993,763,1067 size=700x312
2026-12-03 12:05:28 UTC  CROP  P13 P13_c01.jpg scan_box=725,995,925,1050 size=700x192
2026-12-03 12:05:28 UTC  CROP  P16 P16_c01.jpg scan_box=702,1231,869,1302 size=700x298
2026-12-03 12:05:28 UTC  CROP  P17 P17_c01.jpg scan_box=636,1333,1086,1402 size=700x107
2026-12-03 12:05:28 UTC  CROP  P18 P18_c01.jpg scan_box=564,1421,706,1485 size=700x315
2026-12-03 12:05:28 UTC  CROP  P19 P19_c01.jpg scan_box=327,1482,516,1546 size=700x237
2026-12-03 12:05:29 UTC  CROP  P20 P20_c01.jpg scan_box=418,1556,578,1615 size=700x258
2026-12-03 12:05:29 UTC  CROP  P21 P21_c01.jpg scan_box=983,1522,1273,1623 size=700x244
2026-12-03 12:05:29 UTC  CROP  P22 P22_c01.jpg scan_box=1133,1561,1300,1656 size=700x398
2026-12-03 12:05:29 UTC  CROP  P25 P25_c01.jpg scan_box=1082,1911,1343,1968 size=700x153
2026-12-03 12:05:29 UTC  CROP  P27 P27_c01.jpg scan_box=127,44,251,153 size=700x615 on=G01
2026-12-03 12:06:17 UTC  CROP  P06 P06_c04.jpg scan_box=1456,328,1617,407 size=700x343
2026-12-03 12:06:59 UTC  READINGS  places=22 letters=44 seen_sha256=62701ef188e943a812908c73f09cadf6a9a3dff857c54db23cfa52ac97888d7b
2026-12-03 12:08:47 UTC  CROP  X01 X01_c01.jpg scan_box=550,1079,641,1128 size=700x377 on=G03
2026-12-03 12:09:51 UTC  APPLY  places=22 changed=11 page_sha256=285ee9657522553eed0675931fd47b3b90cebd4d80cd1f7c5f76ebc2aaafff35 answers_sha256=4f15d0876e1fcfddc3317950e100258674de7af98ba7ec62e3e43b6fd4c718e0 unknown_commands=0
2026-12-03 12:09:51 UTC  DONE  all conditions hold
```
