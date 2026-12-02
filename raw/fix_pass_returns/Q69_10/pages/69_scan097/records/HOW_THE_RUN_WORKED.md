# How the run worked: Q69_10_69_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_10_69_097

Page: cote 69, scan 97. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 13 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:56 UTC  PLACES  places=32 pictures=7 his=0 placed_by_map=39
2026-12-02 11:55:16 UTC  CROP  P01 P01_c01.jpg scan_box=205,67,829,241 size=700x195
2026-12-02 11:55:17 UTC  CROP  P01 P01_c02.jpg scan_box=1053,103,1545,237 size=700x191
2026-12-02 11:55:17 UTC  CROP  P02 P02_c01.jpg scan_box=961,235,1260,304 size=700x162 on=G02
2026-12-02 11:55:17 UTC  CROP  P03 P03_c01.jpg scan_box=854,323,1509,485 size=700x173
2026-12-02 11:55:17 UTC  CROP  P03 P03_c02.jpg scan_box=713,503,1514,660 size=700x137 on=G04
2026-12-02 11:55:18 UTC  CROP  P05 P05_c01.jpg scan_box=384,660,753,743 size=700x157 on=G04
2026-12-02 11:55:18 UTC  CROP  P06 P06_c01.jpg scan_box=714,626,987,733 size=700x274 on=G04
2026-12-02 11:55:18 UTC  CROP  P07 P07_c01.jpg scan_box=245,722,632,786 size=700x116 on=G04
2026-12-02 11:55:18 UTC  CROP  P09 P09_c01.jpg scan_box=170,740,859,903 size=700x166
2026-12-02 11:55:18 UTC  CROP  P09 P09_c02.jpg scan_box=761,724,1498,833 size=700x104
2026-12-02 11:55:19 UTC  CROP  P12 P12_c01.jpg scan_box=755,913,894,979 size=700x332
2026-12-02 11:55:19 UTC  CROP  P13 P13_c01.jpg scan_box=213,1015,727,1312 size=700x404 on=G05
2026-12-02 11:55:19 UTC  CROP  P14 P14_c01.jpg scan_box=867,967,1168,1084 size=700x272 on=G05
2026-12-02 11:55:19 UTC  CROP  P15 P15_c01.jpg scan_box=934,1069,1463,1147 size=700x103 on=G05
2026-12-02 11:55:20 UTC  CROP  P16 P16_c01.jpg scan_box=858,1124,1241,1272 size=700x270 on=G05
2026-12-02 11:55:20 UTC  CROP  P17 P17_c01.jpg scan_box=1088,1169,1399,1252 size=700x187 on=G05
2026-12-02 11:55:20 UTC  CROP  P18 P18_c01.jpg scan_box=156,1340,637,1468 size=700x186 on=G05
2026-12-02 11:55:20 UTC  CROP  P19 P19_c01.jpg scan_box=347,1405,1351,1531 size=700x88
2026-12-02 11:55:20 UTC  CROP  P19 P19_c02.jpg scan_box=1058,1132,1937,1427 size=700x235 on=page.jpg
2026-12-02 11:55:21 UTC  CROP  P20 P20_c01.jpg scan_box=623,1505,1350,1578 size=700x70 on=G06
2026-12-02 11:55:21 UTC  CROP  P21 P21_c01.jpg scan_box=255,1642,1364,1803 size=700x102 on=G06
2026-12-02 11:55:21 UTC  CROP  P21 P21_c02.jpg scan_box=910,1761,1537,1973 size=700x237 on=G06
2026-12-02 11:55:21 UTC  CROP  P22 P22_c01.jpg scan_box=227,1952,661,2021 size=700x111 on=G07
2026-12-02 11:55:21 UTC  CROP  P23 P23_c01.jpg scan_box=711,1998,973,2120 size=700x326 on=G07
2026-12-02 11:55:22 UTC  CROP  P24 P24_c01.jpg scan_box=1658,35,2121,165 size=700x197 on=G01
2026-12-02 11:55:22 UTC  CROP  P25 P25_c01.jpg scan_box=1895,90,2392,211 size=700x170 on=G01
2026-12-02 11:55:22 UTC  CROP  P25 P25_c02.jpg scan_box=2177,108,2697,213 size=700x141 on=G01
2026-12-02 11:55:22 UTC  CROP  P26 P26_c01.jpg scan_box=1634,270,1857,420 size=700x471 on=G02
2026-12-02 11:55:22 UTC  CROP  P26 P26_c02.jpg scan_box=1979,317,2424,416 size=700x156 on=G02
2026-12-02 11:55:23 UTC  CROP  P27 P27_c01.jpg scan_box=1573,603,2071,905 size=700x424 on=G04
2026-12-02 11:55:23 UTC  CROP  P28 P28_c01.jpg scan_box=1586,953,2115,1082 size=700x171 on=G05
2026-12-02 11:55:23 UTC  CROP  P29 P29_c01.jpg scan_box=1920,1020,2585,1116 size=700x101 on=G05
2026-12-02 11:55:23 UTC  CROP  P30 P30_c01.jpg scan_box=2243,1277,2512,1354 size=700x200
2026-12-02 11:55:24 UTC  CROP  P32 P32_c01.jpg scan_box=2205,1367,2772,1436 size=700x85
2026-12-02 11:55:24 UTC  CROP  P33 P33_c01.jpg scan_box=1996,1888,2575,2101 size=700x258
2026-12-02 11:55:24 UTC  CROP  P33 P33_c02.jpg scan_box=2159,1688,2710,1971 size=700x360 on=G07
2026-12-02 11:55:24 UTC  CROP  P34 P34_c01.jpg scan_box=2639,1833,2890,1928 size=700x265
2026-12-02 11:55:25 UTC  CROP  P36 P36_c01.jpg scan_box=1597,1952,2470,2182 size=700x184
2026-12-02 11:55:25 UTC  CROP  P37 P37_c01.jpg scan_box=1973,2097,2657,2186 size=700x91
2026-12-02 11:55:25 UTC  CROP  P39 P39_c01.jpg scan_box=2320,2144,2863,2214 size=700x90
2026-12-02 11:55:47 UTC  CROP  P07 P07_c02.jpg scan_box=700,658,980,731 size=700x182 on=G04
2026-12-02 11:55:47 UTC  CROP  P19 P19_c03.jpg scan_box=1557,1295,1912,1514 size=700x432 on=G06
2026-12-02 11:57:33 UTC  READINGS  places=32 letters=63 seen_sha256=a46d5d2fd04f0eaedffe316790c7b3f1e768a6a181bfae6a3eb7b96b0cf9cd40
2026-12-02 11:59:34 UTC  CROP  X01 X01_c01.jpg scan_box=375,643,643,720 size=700x201 on=G04
2026-12-02 11:59:34 UTC  CROP  X02 X02_c01.jpg scan_box=2175,2140,2379,2208 size=700x233 on=G07
2026-12-02 12:02:29 UTC  APPLY  places=32 changed=15 page_sha256=1490d6abc14b8573543cbe23b5441d378df66ab682569d8e45eda290fa1750f2 answers_sha256=e96acd08c9ddaad988dbd9175151218567e96d2eb559a787a4ea9e62c38f92f0 unknown_commands=0
2026-12-02 12:02:29 UTC  DONE  all conditions hold
2026-12-02 12:15:50 UTC  APPLY  places=32 changed=15 page_sha256=1490d6abc14b8573543cbe23b5441d378df66ab682569d8e45eda290fa1750f2 answers_sha256=0784189462f0c8cd8183986ccf448c923f5edb042250646fee9ef84df636ac0e unknown_commands=0
2026-12-02 12:15:50 UTC  DONE  all conditions hold
2026-12-02 12:16:11 UTC  DONE  all conditions hold
```
