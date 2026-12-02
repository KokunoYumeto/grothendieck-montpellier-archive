# How the run worked: Q27_04_27_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_04_27_025

Page: cote 27, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:52 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=32
2026-12-02 12:06:30 UTC  CROP  P03 P03_c01.jpg scan_box=1218,33,1645,161 size=700x210
2026-12-02 12:06:31 UTC  CROP  P07 P07_c01.jpg scan_box=1307,200,1467,380 size=622x700
2026-12-02 12:06:31 UTC  CROP  P08 P08_c01.jpg scan_box=474,356,826,464 size=700x215
2026-12-02 12:06:31 UTC  CROP  P10 P10_c01.jpg scan_box=1530,466,1637,569 size=700x674
2026-12-02 12:06:31 UTC  CROP  P13 P13_c01.jpg scan_box=270,658,466,722 size=700x229
2026-12-02 12:06:31 UTC  CROP  P14 P14_c01.jpg scan_box=576,654,740,715 size=700x260
2026-12-02 12:06:31 UTC  CROP  P16 P16_c01.jpg scan_box=734,897,946,994 size=700x320
2026-12-02 12:06:32 UTC  CROP  P20 P20_c01.jpg scan_box=1180,1477,1356,1561 size=700x334
2026-12-02 12:06:32 UTC  CROP  P21 P21_c01.jpg scan_box=465,1576,830,1633 size=700x109
2026-12-02 12:06:32 UTC  CROP  P22 P22_c01.jpg scan_box=1222,1570,1419,1642 size=700x256
2026-12-02 12:06:32 UTC  CROP  P23 P23_c01.jpg scan_box=308,1669,528,1739 size=700x223
2026-12-02 12:06:32 UTC  CROP  P24 P24_c01.jpg scan_box=819,1669,1194,1731 size=700x116
2026-12-02 12:06:32 UTC  CROP  P27 P27_c01.jpg scan_box=1384,1727,1503,1822 size=700x559
2026-12-02 12:06:33 UTC  CROP  P29 P29_c01.jpg scan_box=324,1939,574,2039 size=700x280 on=G06
2026-12-02 12:06:33 UTC  CROP  P30 P30_c01.jpg scan_box=1217,1915,1457,2008 size=700x271
2026-12-02 12:06:33 UTC  CROP  P31 P31_c01.jpg scan_box=551,1997,689,2060 size=700x320
2026-12-02 12:06:33 UTC  CROP  P32 P32_c01.jpg scan_box=1007,1991,1204,2043 size=700x185
2026-12-02 12:06:33 UTC  CROP  P33 P33_c01.jpg scan_box=37,1306,326,1677 size=545x700 on=page.jpg
2026-12-02 12:06:34 UTC  CROP  P33 P33_c02.jpg scan_box=34,1613,333,2033 size=498x700 on=page.jpg
2026-12-02 12:09:02 UTC  READINGS  places=19 letters=38 seen_sha256=ecdfb63a40291bed793f6d3e9a9813db96bad67d58525ec77f4269e338fba2d2
2026-12-02 12:11:34 UTC  CROP  P29 P29_c02.jpg scan_box=1037,1814,1550,1923 size=700x149 on=G06
2026-12-02 12:11:34 UTC  CROP  X01 X01_c01.jpg scan_box=821,174,1040,257 size=700x265 on=G01
2026-12-02 12:14:00 UTC  APPLY  places=19 changed=7 page_sha256=3ce24e4477677fd797649efca62d5923188d2c2f2394beb49b2a9cdf34505812 answers_sha256=259e0783d7317c6a6796a1766203bc8e4d3ee7ac03c826796a9a0c1f9eed3cec unknown_commands=0
2026-12-02 12:14:01 UTC  DONE  all conditions hold
2026-12-02 12:22:47 UTC  DONE  all conditions hold
```
