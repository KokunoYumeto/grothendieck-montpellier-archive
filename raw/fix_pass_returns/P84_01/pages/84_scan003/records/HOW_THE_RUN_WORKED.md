# How the run worked: P84_01_84_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_01_84_003

Page: cote 84, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 08:26:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 9 |
| SENSE | 4 |
| SKELETON | 12 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 24 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:30 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=35
2026-12-01 18:42:52 UTC  CROP  P01 P01_c01.jpg scan_box=1196,480,1494,584 size=700x244
2026-12-01 18:42:54 UTC  CROP  P02 P02_c01.jpg scan_box=1986,494,2354,680 size=700x354
2026-12-01 18:42:57 UTC  CROP  P03 P03_c01.jpg scan_box=2369,519,2837,701 size=700x272
2026-12-01 18:42:59 UTC  CROP  P04 P04_c01.jpg scan_box=747,1232,1176,1757 size=572x700
2026-12-01 18:43:01 UTC  CROP  P05 P05_c01.jpg scan_box=287,1776,325,2122 size=77x700 on=G02
2026-12-01 18:43:02 UTC  CROP  P08 P08_c01.jpg scan_box=263,1786,295,2166 size=59x700 on=G02
2026-12-01 18:43:04 UTC  CROP  P10 P10_c01.jpg scan_box=220,1778,272,2177 size=91x700
2026-12-01 18:43:06 UTC  CROP  P11 P11_c01.jpg scan_box=187,2126,232,2313 size=168x700
2026-12-01 18:43:08 UTC  CROP  P14 P14_c01.jpg scan_box=1234,1444,1655,1572 size=700x213
2026-12-01 18:43:09 UTC  CROP  P16 P16_c01.jpg scan_box=1380,1576,1567,1684 size=700x404
2026-12-01 18:43:10 UTC  CROP  P17 P17_c01.jpg scan_box=1468,1725,1812,1926 size=700x409
2026-12-01 18:43:11 UTC  CROP  P17 P17_c02.jpg scan_box=1319,1916,1728,2063 size=700x252
2026-12-01 18:43:13 UTC  CROP  P18 P18_c01.jpg scan_box=342,1811,1191,1971 size=700x132
2026-12-01 18:43:14 UTC  CROP  P19 P19_c01.jpg scan_box=330,1935,1154,2111 size=700x150
2026-12-01 18:43:15 UTC  CROP  P20 P20_c01.jpg scan_box=900,2108,1649,2234 size=700x118
2026-12-01 18:43:15 UTC  CROP  P21 P21_c01.jpg scan_box=1814,2148,2128,2326 size=700x397
2026-12-01 18:43:16 UTC  CROP  P22 P22_c01.jpg scan_box=1172,2410,1446,2613 size=700x519
2026-12-01 18:43:16 UTC  CROP  P22 P22_c02.jpg scan_box=1487,2285,2064,2588 size=700x368
2026-12-01 18:43:17 UTC  CROP  P22 P22_c03.jpg scan_box=1179,2645,1480,2761 size=700x270
2026-12-01 18:43:17 UTC  CROP  P23 P23_c01.jpg scan_box=2076,2464,3002,2601 size=700x104
2026-12-01 18:43:18 UTC  CROP  P23 P23_c02.jpg scan_box=2089,2568,2961,2732 size=700x132
2026-12-01 18:43:18 UTC  CROP  P23 P23_c03.jpg scan_box=2384,2727,3052,2869 size=700x149
2026-12-01 18:43:18 UTC  CROP  P24 P24_c01.jpg scan_box=1116,2802,1682,2985 size=700x226
2026-12-01 18:43:19 UTC  CROP  P24 P24_c02.jpg scan_box=1643,2798,2211,2978 size=700x222
2026-12-01 18:43:20 UTC  CROP  P25 P25_c01.jpg scan_box=1850,3054,2577,3215 size=700x155
2026-12-01 18:43:20 UTC  CROP  P28 P28_c01.jpg scan_box=1280,3656,1795,3752 size=700x130
2026-12-01 18:43:21 UTC  CROP  P30 P30_c01.jpg scan_box=928,4005,1495,4110 size=700x130
2026-12-01 18:43:21 UTC  CROP  P32 P32_c01.jpg scan_box=2170,4128,2524,4283 size=700x306
2026-12-01 18:43:22 UTC  CROP  P33 P33_c01.jpg scan_box=805,4214,1397,4296 size=700x97
2026-12-01 18:43:22 UTC  CROP  P34 P34_c01.jpg scan_box=1050,4371,1320,4480 size=700x283
2026-12-01 18:43:23 UTC  CROP  P35 P35_c01.jpg scan_box=1595,4368,2048,4491 size=700x190
2026-12-02 08:05:09 UTC  CROP  P15 P15_c01.jpg scan_box=1847,1434,2278,1558 size=700x201
2026-12-02 08:05:09 UTC  CROP  P18 P18_c02.jpg scan_box=554,1815,863,1944 size=700x292
2026-12-02 08:05:09 UTC  CROP  P20 P20_c02.jpg scan_box=2262,2008,2966,2177 size=700x168
2026-12-02 08:05:09 UTC  CROP  P21 P21_c02.jpg scan_box=1915,2235,2092,2321 size=700x340
2026-12-02 08:05:10 UTC  CROP  P22 P22_c04.jpg scan_box=446,2303,925,2408 size=700x153
2026-12-02 08:05:10 UTC  CROP  P22 P22_c05.jpg scan_box=1725,2356,2258,2536 size=700x236
2026-12-02 08:05:10 UTC  CROP  P23 P23_c04.jpg scan_box=2562,2557,2919,2666 size=700x214
2026-12-02 08:05:10 UTC  CROP  P26 P26_c01.jpg scan_box=2033,3390,2379,3526 size=700x275
2026-12-02 08:05:10 UTC  CROP  P27 P27_c01.jpg scan_box=2540,3518,2791,3670 size=700x424
2026-12-02 08:05:11 UTC  CROP  P35 P35_c02.jpg scan_box=1599,4360,1954,4474 size=700x225
2026-12-02 08:06:16 UTC  READINGS  places=35 letters=70 seen_sha256=8271eb3cecd48863236a992a8963abfb7fe8f43bedf4aa93f25702e4bed1f2f8
2026-12-02 08:07:15 UTC  CROP  P24 P24_c03.jpg scan_box=1671,2844,1929,2983 size=700x377
2026-12-02 08:07:15 UTC  CROP  P18 P18_c03.jpg scan_box=554,2002,769,2117 size=700x374
2026-12-02 08:08:45 UTC  APPLY  places=35 changed=9 page_sha256=19c4ee55842463674c978b6d5fc728408ce5c445781b7c54c6e50b6b68e8e957 answers_sha256=1164f6d3b061896ae853213eaae120771bc0390384560973b20e795fcf864edf unknown_commands=0
2026-12-02 08:08:45 UTC  DONE  all conditions hold
2026-12-02 08:25:55 UTC  APPLY  places=35 changed=9 page_sha256=19c4ee55842463674c978b6d5fc728408ce5c445781b7c54c6e50b6b68e8e957 answers_sha256=55679474bbd0cae8f4f6ad40856ecaecb5a0ec49e8fcdbb3393034e5878ff455 unknown_commands=0
2026-12-02 08:25:55 UTC  DONE  all conditions hold
2026-12-02 08:26:35 UTC  DONE  all conditions hold
```
