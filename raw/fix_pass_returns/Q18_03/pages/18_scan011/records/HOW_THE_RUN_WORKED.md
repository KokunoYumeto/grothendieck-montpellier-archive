# How the run worked: Q18_03_18_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_03_18_011

Page: cote 18, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:09:48 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=24
2026-12-02 09:11:54 UTC  CROP  P01 P01_c01.jpg scan_box=119,74,553,181 size=700x173
2026-12-02 09:11:54 UTC  CROP  P02 P02_c01.jpg scan_box=60,233,521,435 size=700x307
2026-12-02 09:11:55 UTC  CROP  P02 P02_c02.jpg scan_box=791,72,1436,279 size=700x225
2026-12-02 09:11:55 UTC  CROP  P03 P03_c01.jpg scan_box=949,318,1224,510 size=700x489
2026-12-02 09:11:56 UTC  CROP  P04 P04_c01.jpg scan_box=95,449,638,836 size=700x499
2026-12-02 09:11:56 UTC  CROP  P06 P06_c01.jpg scan_box=116,955,294,1087 size=700x519
2026-12-02 09:11:57 UTC  CROP  P07 P07_c01.jpg scan_box=505,933,923,1015 size=700x137
2026-12-02 09:11:57 UTC  CROP  P08 P08_c01.jpg scan_box=417,1011,692,1096 size=700x216
2026-12-02 09:11:58 UTC  CROP  P10 P10_c01.jpg scan_box=340,1090,575,1151 size=700x182
2026-12-02 09:11:59 UTC  CROP  P11 P11_c01.jpg scan_box=337,1138,617,1221 size=700x208
2026-12-02 09:11:59 UTC  CROP  P12 P12_c01.jpg scan_box=348,1195,1113,1276 size=700x74
2026-12-02 09:12:00 UTC  CROP  P13 P13_c01.jpg scan_box=441,1247,746,1338 size=700x209
2026-12-02 09:12:01 UTC  CROP  P14 P14_c01.jpg scan_box=731,1229,1061,1314 size=700x180
2026-12-02 09:12:01 UTC  CROP  P15 P15_c01.jpg scan_box=1169,1221,1285,1298 size=700x465
2026-12-02 09:12:02 UTC  CROP  P16 P16_c01.jpg scan_box=222,1386,530,1577 size=700x434 on=G03
2026-12-02 09:12:02 UTC  CROP  P17 P17_c01.jpg scan_box=218,1598,671,1783 size=700x286 on=G04
2026-12-02 09:12:02 UTC  CROP  P17 P17_c02.jpg scan_box=213,1761,675,2048 size=700x435 on=G04
2026-12-02 09:12:03 UTC  CROP  P18 P18_c01.jpg scan_box=225,2058,666,2116 size=700x92 on=G04
2026-12-02 09:12:04 UTC  CROP  P19 P19_c01.jpg scan_box=216,2099,671,2149 size=700x77
2026-12-02 09:12:04 UTC  CROP  P20 P20_c01.jpg scan_box=773,1769,925,1829 size=700x276
2026-12-02 09:12:05 UTC  CROP  P21 P21_c01.jpg scan_box=1056,1761,1574,1861 size=700x135
2026-12-02 09:12:05 UTC  CROP  P22 P22_c01.jpg scan_box=948,1837,1118,1883 size=700x189
2026-12-02 09:12:06 UTC  CROP  P23 P23_c01.jpg scan_box=958,1877,1121,1913 size=700x155
2026-12-02 09:12:06 UTC  CROP  P24 P24_c01.jpg scan_box=820,1927,1414,2125 size=700x233
2026-12-02 09:12:06 UTC  CROP  P25 P25_c01.jpg scan_box=1320,306,1641,661 size=633x700 on=G01
2026-12-02 09:12:07 UTC  CROP  P26 P26_c01.jpg scan_box=691,538,1186,886 size=700x492 on=G01
2026-12-02 09:12:07 UTC  CROP  P27 P27_c01.jpg scan_box=1114,713,1674,955 size=700x302 on=G02
2026-12-02 09:12:07 UTC  CROP  P29 P29_c01.jpg scan_box=1331,1192,1664,1357 size=700x347 on=G03
2026-12-02 09:12:08 UTC  CROP  P31 P31_c01.jpg scan_box=24,2026,278,2152 size=700x347 on=G04
2026-12-02 09:14:14 UTC  CROP  P25 P25_c02.jpg scan_box=1343,625,1649,769 size=700x329 on=G01
2026-12-02 09:14:15 UTC  CROP  P26 P26_c02.jpg scan_box=814,571,1260,880 size=700x485 on=G01
2026-12-02 09:14:15 UTC  CROP  X01 X01_c01.jpg scan_box=1219,963,1681,1217 size=700x385 on=G02
2026-12-02 09:14:15 UTC  CROP  P12 P12_c02.jpg scan_box=770,1213,1078,1270 size=700x130 on=G02
2026-12-02 09:15:44 UTC  READINGS  places=27 letters=49 seen_sha256=dda0c8c3cbf70449e3d09255e5c823ad32a001166e5b8e2b5f557db7481cbc14
2026-12-02 09:21:02 UTC  APPLY  places=27 changed=13 page_sha256=ea1737af6a4efe9b267531a6307cd40a6d22e3d725c628807aafa3dd84529973 answers_sha256=4098e68ebe52c02abc0bfec5c9e29a9212f5177419403e371f4df2a548dbecd8 unknown_commands=0
2026-12-02 09:21:02 UTC  DONE  all conditions hold
2026-12-02 09:43:44 UTC  DONE  all conditions hold
```
