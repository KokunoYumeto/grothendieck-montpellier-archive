# How the run worked: Q121_10_121_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_10_121_014

Page: cote 121, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: P08 (none (G03 x0.81)), P12 (none (G03 x0.81)).

## The log

```
2026-12-02 09:14:17 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 09:15:18 UTC  CROP  P01 P01_c01.jpg scan_box=1153,43,1570,151 size=700x181
2026-12-02 09:15:18 UTC  CROP  P03 P03_c01.jpg scan_box=1033,232,1138,313 size=700x540
2026-12-02 09:15:18 UTC  CROP  P05 P05_c01.jpg scan_box=646,355,892,466 size=700x316
2026-12-02 09:15:18 UTC  CROP  P06 P06_c01.jpg scan_box=1104,350,1343,446 size=700x281
2026-12-02 09:15:18 UTC  CROP  P07 P07_c01.jpg scan_box=1068,555,1235,684 size=700x541
2026-12-02 09:15:18 UTC  CROP  P07 P07_c02.jpg scan_box=1222,576,1647,706 size=700x214
2026-12-02 09:15:19 UTC  CROP  P09 P09_c01.jpg scan_box=622,825,915,908 size=700x198
2026-12-02 09:15:19 UTC  CROP  P11 P11_c01.jpg scan_box=1295,1058,1380,1133 size=700x618
2026-12-02 09:15:19 UTC  CROP  P13 P13_c01.jpg scan_box=502,1200,812,1288 size=700x199
2026-12-02 09:15:19 UTC  CROP  P14 P14_c01.jpg scan_box=279,1434,430,1513 size=700x366
2026-12-02 09:15:19 UTC  CROP  P16 P16_c01.jpg scan_box=275,1673,416,1734 size=700x303
2026-12-02 09:15:19 UTC  CROP  P18 P18_c01.jpg scan_box=1421,1652,1631,1740 size=700x293
2026-12-02 09:15:20 UTC  CROP  P19 P19_c01.jpg scan_box=1280,1761,1582,1879 size=700x274
2026-12-02 09:15:20 UTC  CROP  P20 P20_c01.jpg scan_box=319,1914,590,2014 size=700x258
2026-12-02 09:15:20 UTC  CROP  P20 P20_c02.jpg scan_box=923,1844,1585,1928 size=700x89
2026-12-02 09:15:20 UTC  CROP  P21 P21_c01.jpg scan_box=1127,1926,1251,1986 size=700x339
2026-12-02 09:15:20 UTC  CROP  P22 P22_c01.jpg scan_box=660,2105,792,2192 size=700x461
2026-12-02 09:15:20 UTC  CROP  P23 P23_c01.jpg scan_box=1025,2111,1252,2196 size=700x262
2026-12-02 09:15:21 UTC  CROP  P24 P24_c01.jpg scan_box=1006,2211,1270,2307 size=700x255
2026-12-02 09:15:21 UTC  CROP  X01 X01_c01.jpg scan_box=866,2204,987,2289 size=700x492 on=G05
2026-12-02 09:16:25 UTC  READINGS  places=17 letters=34 seen_sha256=7ceff379479f210676c5126a3391d0a001d0bb126f7675a3ca8b14dce5dbc1ce
2026-12-02 09:17:55 UTC  CROP  X03 X03_c01.jpg scan_box=1271,1826,1592,1937 size=700x242 on=G05
2026-12-02 09:19:46 UTC  APPLY  places=17 changed=11 page_sha256=ab381857e44acdec6005a3d26b921b1942087261c0d7b5629321976c895e8f70 answers_sha256=fcf822fc55ca2daee83b63389b082e4a8c2327d0b3a367ae075e96d3ebf2d915 unknown_commands=0
2026-12-02 09:19:47 UTC  DONE  all conditions hold
2026-12-02 09:36:25 UTC  CROP  X04 X04_c01.jpg scan_box=927,1761,1095,1834 size=700x304 on=G04
2026-12-02 09:37:27 UTC  APPLY  places=17 changed=12 page_sha256=ef0981f173e0cd075fdae326e4ba02f32c9100c84fef48b9296466150edbc1d4 answers_sha256=fcf822fc55ca2daee83b63389b082e4a8c2327d0b3a367ae075e96d3ebf2d915 unknown_commands=0
2026-12-02 09:37:27 UTC  DONE  all conditions hold
2026-12-02 09:39:27 UTC  APPLY  places=17 changed=12 page_sha256=ef0981f173e0cd075fdae326e4ba02f32c9100c84fef48b9296466150edbc1d4 answers_sha256=6f8a8e5403799bce26195cb0d474a8c99f5026084f3bd194d8633416c34fa157 unknown_commands=0
2026-12-02 09:39:27 UTC  DONE  all conditions hold
2026-12-02 09:49:08 UTC  DONE  all conditions hold
```
