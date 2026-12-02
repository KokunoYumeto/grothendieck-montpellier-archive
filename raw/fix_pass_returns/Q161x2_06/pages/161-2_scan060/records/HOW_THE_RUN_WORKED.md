# How the run worked: Q161x2_06_161-2_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_06_161-2_060

Page: cote 161-2, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 44 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

44 places listed.

| by choice | places |
|---|---|
| a letter | 32 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 28 |

| confidence | places |
|---|---|
| high | 33 |
| low | 9 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 35 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:54 UTC  PLACES  places=44 pictures=8 his=0 placed_by_map=55
2026-12-02 08:30:22 UTC  CROP  P01 P01_c01.jpg scan_box=828,178,997,257 size=700x327
2026-12-02 08:30:23 UTC  CROP  P04 P04_c01.jpg scan_box=1021,260,1501,328 size=700x99
2026-12-02 08:30:23 UTC  CROP  P05 P05_c01.jpg scan_box=303,327,716,410 size=700x141
2026-12-02 08:30:23 UTC  CROP  P09 P09_c01.jpg scan_box=832,534,957,593 size=700x330
2026-12-02 08:30:23 UTC  CROP  P10 P10_c01.jpg scan_box=1112,541,1232,590 size=700x286
2026-12-02 08:30:23 UTC  CROP  P12 P12_c01.jpg scan_box=809,586,947,655 size=700x350
2026-12-02 08:30:24 UTC  CROP  P13 P13_c01.jpg scan_box=344,636,844,688 size=700x73
2026-12-02 08:30:24 UTC  CROP  P14 P14_c01.jpg scan_box=322,680,434,730 size=700x312
2026-12-02 08:30:24 UTC  CROP  P15 P15_c01.jpg scan_box=916,694,1039,766 size=700x410
2026-12-02 08:30:24 UTC  CROP  P16 P16_c01.jpg scan_box=1197,658,1366,734 size=700x315
2026-12-02 08:30:24 UTC  CROP  P17 P17_c01.jpg scan_box=224,836,430,886 size=700x170
2026-12-02 08:30:24 UTC  CROP  P18 P18_c01.jpg scan_box=713,857,803,915 size=700x451
2026-12-02 08:30:25 UTC  CROP  P19 P19_c01.jpg scan_box=877,787,1174,877 size=700x212
2026-12-02 08:30:25 UTC  CROP  P20 P20_c01.jpg scan_box=561,922,739,999 size=700x303
2026-12-02 08:30:25 UTC  CROP  P21 P21_c01.jpg scan_box=719,898,891,978 size=700x326
2026-12-02 08:30:25 UTC  CROP  P22 P22_c01.jpg scan_box=376,965,732,1041 size=700x149
2026-12-02 08:30:25 UTC  CROP  P23 P23_c01.jpg scan_box=525,998,603,1052 size=700x485
2026-12-02 08:30:25 UTC  CROP  P25 P25_c01.jpg scan_box=383,1084,642,1151 size=700x181
2026-12-02 08:30:26 UTC  CROP  P27 P27_c01.jpg scan_box=720,1251,1070,1332 size=700x162
2026-12-02 08:30:26 UTC  CROP  P29 P29_c01.jpg scan_box=1418,1271,1568,1342 size=700x331
2026-12-02 08:30:26 UTC  CROP  P31 P31_c01.jpg scan_box=237,1440,696,1516 size=700x116
2026-12-02 08:30:26 UTC  CROP  P34 P34_c01.jpg scan_box=1160,1470,1267,1545 size=700x491
2026-12-02 08:30:26 UTC  CROP  P39 P39_c01.jpg scan_box=1452,1575,1662,1645 size=700x233
2026-12-02 08:30:27 UTC  CROP  P41 P41_c01.jpg scan_box=657,1736,876,1796 size=700x192
2026-12-02 08:30:27 UTC  CROP  P42 P42_c01.jpg scan_box=591,1704,778,1753 size=700x183
2026-12-02 08:30:27 UTC  CROP  P43 P43_c01.jpg scan_box=1134,1701,1302,1767 size=700x275
2026-12-02 08:30:27 UTC  CROP  P45 P45_c01.jpg scan_box=1480,1686,1687,1754 size=700x230
2026-12-02 08:30:27 UTC  CROP  P48 P48_c01.jpg scan_box=820,1763,999,1839 size=700x297
2026-12-02 08:30:27 UTC  CROP  P49 P49_c01.jpg scan_box=1538,1758,1699,1834 size=700x330
2026-12-02 08:30:27 UTC  CROP  P50 P50_c01.jpg scan_box=843,1839,1214,1898 size=700x111
2026-12-02 08:30:28 UTC  CROP  P52 P52_c01.jpg scan_box=1364,1804,1490,1875 size=700x394
2026-12-02 08:30:28 UTC  CROP  P53 P53_c01.jpg scan_box=1027,1932,1639,1998 size=700x75
2026-12-02 08:30:28 UTC  CROP  P54 P54_c01.jpg scan_box=378,1967,992,2093 size=700x144
2026-12-02 08:30:28 UTC  CROP  P54 P54_c02.jpg scan_box=1320,1955,1686,2033 size=700x149
2026-12-02 08:30:28 UTC  CROP  P55 P55_c01.jpg scan_box=1361,1916,1697,1984 size=700x142
2026-12-02 08:30:28 UTC  CROP  P56 P56_c01.jpg scan_box=64,1696,297,1815 size=700x358
2026-12-02 08:30:29 UTC  CROP  P57 P57_c01.jpg scan_box=32,1858,300,1990 size=700x345
2026-12-02 08:30:29 UTC  CROP  P58 P58_c01.jpg scan_box=44,1950,265,2138 size=700x595
2026-12-02 08:30:29 UTC  CROP  P59 P59_c01.jpg scan_box=192,2031,489,2182 size=700x356
2026-12-02 08:30:29 UTC  CROP  P60 P60_c01.jpg scan_box=478,2104,972,2213 size=700x154 on=G07
2026-12-02 08:30:29 UTC  CROP  P61 P61_c01.jpg scan_box=984,2108,1398,2203 size=700x161 on=G07
2026-12-02 08:30:29 UTC  CROP  P62 P62_c01.jpg scan_box=1488,2065,1705,2216 size=700x487 on=G07
2026-12-02 08:32:09 UTC  READINGS  places=44 letters=88 seen_sha256=24a3afdaa51f36bacd41c9cb727594995fb27b17892d2cd05a6cebd1b98d1f68
2026-12-02 08:33:26 UTC  CROP  P49 P49_c02.jpg scan_box=1633,1764,1727,1825 size=700x454
2026-12-02 08:33:26 UTC  CROP  P55 P55_c02.jpg scan_box=192,2027,485,2187 size=700x382 on=M01
2026-12-02 08:33:26 UTC  CROP  P57 P57_c02.jpg scan_box=1483,1676,1691,1751 size=700x252 on=G06
2026-12-02 08:33:26 UTC  CROP  P58 P58_c02.jpg scan_box=22,1856,286,1997 size=700x374 on=M01
2026-12-02 08:33:26 UTC  CROP  P59 P59_c02.jpg scan_box=39,1952,276,2138 size=700x549 on=M01
2026-12-02 08:34:22 UTC  CROP  X01 X01_c01.jpg scan_box=1227,1818,1376,1882 size=700x301 on=G07
2026-12-02 08:37:34 UTC  APPLY  places=44 changed=7 page_sha256=010ebb48b4f1aac9244b1da3b05a849f8d04127cd3a4d8bc8895aeb60bcf7c76 answers_sha256=905c52776ae34ac9351da5c9228d637e98671c797f0384023ae016febfef57c4 unknown_commands=0
2026-12-02 08:37:35 UTC  DONE  all conditions hold
2026-12-02 08:56:34 UTC  DONE  all conditions hold
2026-12-02 08:59:50 UTC  DONE  all conditions hold
```
