# How the run worked: P79_14_79_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_14_79_189

Page: cote 79, scan 189. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:40:27 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=25
2026-12-01 18:41:26 UTC  CROP  P02 P02_c01.jpg scan_box=873,148,1068,242 size=700x337
2026-12-01 18:41:27 UTC  CROP  P04 P04_c01.jpg scan_box=696,244,1162,332 size=700x132
2026-12-01 18:41:27 UTC  CROP  P05 P05_c01.jpg scan_box=684,323,1090,407 size=700x145
2026-12-01 18:41:27 UTC  CROP  P07 P07_c01.jpg scan_box=713,532,868,628 size=700x434
2026-12-01 18:41:28 UTC  CROP  P08 P08_c01.jpg scan_box=474,815,684,912 size=700x323
2026-12-01 18:41:29 UTC  CROP  P08 P08_c02.jpg scan_box=665,700,988,815 size=700x249
2026-12-01 18:41:29 UTC  CROP  P09 P09_c01.jpg scan_box=802,876,890,965 size=692x700
2026-12-01 18:41:30 UTC  CROP  P10 P10_c01.jpg scan_box=1085,938,1403,1066 size=700x282
2026-12-01 18:41:31 UTC  CROP  P10 P10_c02.jpg scan_box=1397,925,1624,1024 size=700x305
2026-12-01 18:41:33 UTC  CROP  P10 P10_c03.jpg scan_box=503,996,884,1091 size=700x175
2026-12-01 18:41:33 UTC  CROP  P11 P11_c01.jpg scan_box=1433,1042,1559,1129 size=700x483
2026-12-01 18:41:34 UTC  CROP  P13 P13_c01.jpg scan_box=597,1239,1437,1431 size=700x160
2026-12-01 18:41:34 UTC  CROP  P14 P14_c01.jpg scan_box=1359,1392,1494,1465 size=700x379
2026-12-01 18:41:35 UTC  CROP  P14 P14_c02.jpg scan_box=537,1406,632,1493 size=700x641
2026-12-01 18:41:35 UTC  CROP  P15 P15_c01.jpg scan_box=1108,1494,1458,1647 size=700x306
2026-12-01 18:41:36 UTC  CROP  P16 P16_c01.jpg scan_box=1078,1578,1635,1709 size=700x165
2026-12-01 18:41:37 UTC  CROP  P17 P17_c01.jpg scan_box=53,1708,488,1834 size=700x203
2026-12-01 18:41:37 UTC  CROP  P19 P19_c01.jpg scan_box=1169,1809,1661,1925 size=700x165
2026-12-01 18:41:38 UTC  CROP  P20 P20_c01.jpg scan_box=488,2037,710,2159 size=700x385
2026-12-01 18:41:38 UTC  CROP  P22 P22_c01.jpg scan_box=318,2212,431,2276 size=700x396
2026-12-01 18:41:38 UTC  CROP  P23 P23_c01.jpg scan_box=685,2131,886,2239 size=700x376
2026-12-01 18:41:39 UTC  CROP  P23 P23_c02.jpg scan_box=897,2108,1162,2212 size=700x275
2026-12-01 18:41:39 UTC  CROP  P24 P24_c01.jpg scan_box=1251,2077,1480,2162 size=700x260
2026-12-01 18:41:39 UTC  CROP  P25 P25_c01.jpg scan_box=302,2276,402,2333 size=700x399
2026-12-01 18:42:45 UTC  READINGS  places=19 letters=38 seen_sha256=ddc2b833db173ba463d5590c4fd4ed7f39acedc10436807ba4c792b93912ec06
2026-12-02 07:59:22 UTC  APPLY  places=19 changed=7 page_sha256=34362e744fe34d72bc7b49d5bcd07ca4e6534d5884c748e9205a819c749e4c06 answers_sha256=3b8f77d5ae2b22e6f00cf33f90b3a6a1d8a606db1d80bb52072c9df1d6f2e54c unknown_commands=0
2026-12-02 07:59:23 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:00:04 UTC  APPLY  places=19 changed=7 page_sha256=34362e744fe34d72bc7b49d5bcd07ca4e6534d5884c748e9205a819c749e4c06 answers_sha256=3b8f77d5ae2b22e6f00cf33f90b3a6a1d8a606db1d80bb52072c9df1d6f2e54c unknown_commands=0
2026-12-02 08:00:04 UTC  DONE  all conditions hold
2026-12-02 08:33:56 UTC  DONE  all conditions hold
```
