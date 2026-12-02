# How the run worked: P79_11_79_177

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_11_79_177

Page: cote 79, scan 177. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:14:41 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=17
2026-12-02 08:17:05 UTC  CROP  P01 P01_c01.jpg scan_box=1072,124,1558,253 size=700x186
2026-12-02 08:17:05 UTC  CROP  P01 P01_c02.jpg scan_box=776,338,1103,451 size=700x242
2026-12-02 08:17:06 UTC  CROP  P02 P02_c01.jpg scan_box=383,597,651,712 size=700x300
2026-12-02 08:17:06 UTC  CROP  P02 P02_c02.jpg scan_box=338,688,746,821 size=700x228
2026-12-02 08:17:06 UTC  CROP  P03 P03_c01.jpg scan_box=768,899,1229,1067 size=700x255
2026-12-02 08:17:06 UTC  CROP  P04 P04_c01.jpg scan_box=355,1086,793,1207 size=700x193
2026-12-02 08:17:06 UTC  CROP  P05 P05_c01.jpg scan_box=986,1057,1483,1253 size=700x276
2026-12-02 08:17:06 UTC  CROP  P06 P06_c01.jpg scan_box=329,1309,883,1446 size=700x173
2026-12-02 08:17:07 UTC  CROP  P07 P07_c01.jpg scan_box=492,1388,816,1525 size=700x296
2026-12-02 08:17:07 UTC  CROP  P07 P07_c02.jpg scan_box=965,1428,1351,1539 size=700x201 on=G03
2026-12-02 08:17:07 UTC  CROP  P08 P08_c01.jpg scan_box=555,1650,825,1754 size=700x270
2026-12-02 08:17:07 UTC  CROP  P08 P08_c02.jpg scan_box=322,1759,830,1921 size=700x223
2026-12-02 08:17:07 UTC  CROP  P09 P09_c01.jpg scan_box=718,1841,1009,2008 size=700x402
2026-12-02 08:17:07 UTC  CROP  P09 P09_c02.jpg scan_box=991,1864,1570,2073 size=700x253
2026-12-02 08:17:07 UTC  CROP  P10 P10_c01.jpg scan_box=399,2082,716,2194 size=700x247
2026-12-02 08:17:07 UTC  CROP  P11 P11_c01.jpg scan_box=1017,2020,1505,2136 size=700x166
2026-12-02 08:17:08 UTC  CROP  P12 P12_c01.jpg scan_box=1299,2047,1600,2148 size=700x235
2026-12-02 08:17:08 UTC  CROP  P13 P13_c01.jpg scan_box=429,2206,701,2292 size=700x221
2026-12-02 08:17:08 UTC  CROP  P14 P14_c01.jpg scan_box=807,2181,1135,2279 size=700x209
2026-12-02 08:17:08 UTC  CROP  P15 P15_c01.jpg scan_box=1155,2129,1461,2233 size=700x238
2026-12-02 08:17:08 UTC  CROP  P16 P16_c01.jpg scan_box=1461,2099,1633,2222 size=700x501
2026-12-02 08:17:08 UTC  CROP  P17 P17_c01.jpg scan_box=384,2263,975,2341 size=700x92
2026-12-02 08:17:08 UTC  CROP  P18 P18_c01.jpg scan_box=19,283,399,554 size=700x499 on=page.jpg
2026-12-02 08:19:17 UTC  READINGS  places=18 letters=36 seen_sha256=bdca3b5f47b1ce2a1ef6d42a09b5159aff712d038418a441cc70950af6b896e8
2026-12-02 08:24:59 UTC  APPLY  places=18 changed=10 page_sha256=8497b8e499373c182ba7823cd6d41800054b4b676b142f87a2a51e38cae90444 answers_sha256=5bed8dd605dbf2bf03e51726fb7a00b2137baca7d18d97ca55cbea21e288d7b8 unknown_commands=0
2026-12-02 08:24:59 UTC  DONE  all conditions hold
2026-12-02 08:32:01 UTC  APPLY  places=18 changed=10 page_sha256=8497b8e499373c182ba7823cd6d41800054b4b676b142f87a2a51e38cae90444 answers_sha256=d9e1a42153c8d8909db078f29b31002d2066fdf34b9869be47e58c5c65a09706 unknown_commands=0
2026-12-02 08:32:01 UTC  DONE  all conditions hold
2026-12-02 08:33:08 UTC  DONE  all conditions hold
2026-12-02 08:34:59 UTC  DONE  all conditions hold
```
