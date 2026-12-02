# How the run worked: Q105_05_105_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_05_105_046

Page: cote 105, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:51 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=30
2026-12-02 11:49:17 UTC  CROP  P01 P01_c01.jpg scan_box=487,167,1074,481 size=700x374
2026-12-02 11:49:17 UTC  CROP  P02 P02_c01.jpg scan_box=1228,546,1548,643 size=700x212
2026-12-02 11:49:17 UTC  CROP  P03 P03_c01.jpg scan_box=337,610,653,760 size=700x332
2026-12-02 11:49:17 UTC  CROP  P03 P03_c02.jpg scan_box=614,633,1063,758 size=700x195
2026-12-02 11:49:17 UTC  CROP  P04 P04_c01.jpg scan_box=696,882,1094,1027 size=700x255 on=G02
2026-12-02 11:49:17 UTC  CROP  P05 P05_c01.jpg scan_box=783,1063,1222,1160 size=700x155 on=G02
2026-12-02 11:49:18 UTC  CROP  P06 P06_c01.jpg scan_box=447,1155,814,1271 size=700x221 on=G02
2026-12-02 11:49:18 UTC  CROP  P08 P08_c01.jpg scan_box=484,1364,874,1489 size=700x224
2026-12-02 11:49:18 UTC  CROP  P09 P09_c01.jpg scan_box=597,1465,1235,1585 size=700x132 on=G03
2026-12-02 11:49:18 UTC  CROP  P10 P10_c01.jpg scan_box=605,1583,951,1692 size=700x221 on=G03
2026-12-02 11:49:18 UTC  CROP  P11 P11_c01.jpg scan_box=514,1673,1048,1764 size=700x119 on=G03
2026-12-02 11:49:18 UTC  CROP  P12 P12_c01.jpg scan_box=471,1756,739,1849 size=700x243 on=G03
2026-12-02 11:49:19 UTC  CROP  P14 P14_c01.jpg scan_box=1101,1884,1455,1979 size=700x188 on=G03
2026-12-02 11:49:19 UTC  CROP  P15 P15_c01.jpg scan_box=1914,38,2415,323 size=700x398 on=G01
2026-12-02 11:49:19 UTC  CROP  P15 P15_c02.jpg scan_box=1974,321,2457,516 size=700x283 on=G01
2026-12-02 11:49:19 UTC  CROP  P16 P16_c01.jpg scan_box=2416,556,2584,658 size=700x425 on=G01
2026-12-02 11:49:51 UTC  CROP  P12 P12_c02.jpg scan_box=402,1758,495,1845 size=700x655 on=G03
2026-12-02 11:49:51 UTC  CROP  P18 P18_c01.jpg scan_box=1838,822,2294,947 size=700x192 on=G02
2026-12-02 11:49:51 UTC  CROP  P18 P18_c02.jpg scan_box=2233,813,2832,944 size=700x153 on=G02
2026-12-02 11:49:51 UTC  CROP  P19 P19_c01.jpg scan_box=1945,956,2404,1065 size=700x166 on=G02
2026-12-02 11:49:52 UTC  CROP  P20 P20_c01.jpg scan_box=2685,1017,2958,1114 size=700x249 on=G02
2026-12-02 11:49:52 UTC  CROP  P22 P22_c01.jpg scan_box=2328,1152,2580,1257 size=700x292 on=G02
2026-12-02 11:49:52 UTC  CROP  P23 P23_c01.jpg scan_box=2575,1165,2861,1256 size=700x223 on=G02
2026-12-02 11:49:52 UTC  CROP  P24 P24_c01.jpg scan_box=1712,1262,2245,1478 size=700x284 on=G02
2026-12-02 11:49:53 UTC  CROP  P24 P24_c02.jpg scan_box=2292,1257,2820,1389 size=700x175 on=G02
2026-12-02 11:49:53 UTC  CROP  P25 P25_c01.jpg scan_box=1785,1616,1902,1727 size=700x664
2026-12-02 11:49:53 UTC  CROP  P26 P26_c01.jpg scan_box=2566,1586,2961,1753 size=700x296 on=page.jpg
2026-12-02 11:49:53 UTC  CROP  P27 P27_c01.jpg scan_box=1980,1868,2346,1966 size=700x187 on=G04
2026-12-02 11:49:53 UTC  CROP  P28 P28_c01.jpg scan_box=1739,1942,2134,2037 size=700x168 on=G04
2026-12-02 11:49:53 UTC  CROP  P29 P29_c01.jpg scan_box=2455,1953,2584,2042 size=700x483 on=G04
2026-12-02 11:49:54 UTC  CROP  P30 P30_c01.jpg scan_box=2005,2071,2570,2172 size=700x125
2026-12-02 11:49:54 UTC  CROP  P31 P31_c01.jpg scan_box=2669,88,2987,660 size=389x700 on=page.jpg
2026-12-02 11:49:54 UTC  CROP  P32 P32_c01.jpg scan_box=1510,1695,1772,2125 size=427x700 on=G03
2026-12-02 11:50:47 UTC  CROP  P14 P14_c02.jpg scan_box=1012,1882,1408,1987 size=700x186 on=G03
2026-12-02 11:50:47 UTC  CROP  P26 P26_c02.jpg scan_box=2675,1627,3013,1789 size=700x336 on=page.jpg
2026-12-02 11:50:47 UTC  CROP  P32 P32_c02.jpg scan_box=1350,1669,1762,2134 size=620x700 on=G03
2026-12-02 11:53:29 UTC  READINGS  places=28 letters=56 seen_sha256=0711a139464c57aeaadeff8bf78b8545cc1cd477e731507fe3fe7415052be3a1
2026-12-02 11:57:49 UTC  CROP  X01 X01_c01.jpg scan_box=264,1886,763,2087 size=700x282 on=G03
2026-12-02 11:58:07 UTC  CROP  P17 P17_c01.jpg scan_box=1853,662,2334,791 size=700x188 on=G01
2026-12-02 12:01:47 UTC  APPLY  places=28 changed=25 page_sha256=204d18ae07e2bae5c86298f87da23c45afe0f4c300eac21fd4db215a392da56b answers_sha256=3a015158fb3a753ef35d30e5c167bbbb9ffd618ef2d8a0d7d7d267e1d44ee47e unknown_commands=0
2026-12-02 12:01:47 UTC  DONE  all conditions hold
2026-12-02 12:07:53 UTC  DONE  all conditions hold
```
