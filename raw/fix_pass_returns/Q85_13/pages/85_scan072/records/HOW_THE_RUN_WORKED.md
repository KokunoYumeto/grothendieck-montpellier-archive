# How the run worked: Q85_13_85_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_13_85_072

Page: cote 85, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:54 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-02 12:49:27 UTC  CROP  P01 P01_c01.jpg scan_box=521,65,1024,167 size=700x142
2026-12-02 12:49:27 UTC  CROP  P02 P02_c01.jpg scan_box=586,271,861,343 size=700x183
2026-12-02 12:49:28 UTC  CROP  P02 P02_c02.jpg scan_box=1230,220,1654,350 size=700x215
2026-12-02 12:49:28 UTC  CROP  P02 P02_c03.jpg scan_box=840,373,1170,452 size=700x168
2026-12-02 12:49:28 UTC  CROP  P02 P02_c04.jpg scan_box=1188,451,1409,547 size=700x304
2026-12-02 12:49:28 UTC  CROP  P03 P03_c01.jpg scan_box=653,513,960,672 size=700x363
2026-12-02 12:49:29 UTC  CROP  P03 P03_c02.jpg scan_box=653,671,1196,775 size=700x134
2026-12-02 12:49:29 UTC  CROP  P04 P04_c01.jpg scan_box=261,782,683,944 size=700x269
2026-12-02 12:49:29 UTC  CROP  P04 P04_c02.jpg scan_box=691,790,967,874 size=700x213
2026-12-02 12:49:29 UTC  CROP  P05 P05_c01.jpg scan_box=39,852,335,1056 size=700x482
2026-12-02 12:49:30 UTC  CROP  P06 P06_c01.jpg scan_box=1021,794,1638,955 size=700x183
2026-12-02 12:49:30 UTC  CROP  P07 P07_c01.jpg scan_box=605,942,1061,1066 size=700x190
2026-12-02 12:49:30 UTC  CROP  P07 P07_c02.jpg scan_box=563,1090,996,1261 size=700x276
2026-12-02 12:49:31 UTC  CROP  P08 P08_c01.jpg scan_box=996,1039,1458,1317 size=700x421
2026-12-02 12:49:31 UTC  CROP  P09 P09_c01.jpg scan_box=106,1304,764,1442 size=700x147
2026-12-02 12:49:31 UTC  CROP  P09 P09_c02.jpg scan_box=927,1312,1466,1427 size=700x149
2026-12-02 12:49:31 UTC  CROP  P10 P10_c01.jpg scan_box=109,1451,569,1652 size=700x306 on=G04
2026-12-02 12:49:32 UTC  CROP  P11 P11_c01.jpg scan_box=969,1548,1555,1680 size=700x158
2026-12-02 12:49:32 UTC  CROP  P12 P12_c01.jpg scan_box=150,1671,650,1791 size=700x168
2026-12-02 12:49:32 UTC  CROP  P12 P12_c02.jpg scan_box=223,1782,818,1926 size=700x169
2026-12-02 12:49:32 UTC  CROP  P13 P13_c01.jpg scan_box=891,1745,1591,1899 size=700x154
2026-12-02 12:49:33 UTC  CROP  P14 P14_c01.jpg scan_box=430,1948,712,2116 size=700x417
2026-12-02 12:49:33 UTC  CROP  P14 P14_c02.jpg scan_box=716,1943,1225,2142 size=700x274
2026-12-02 12:49:33 UTC  CROP  P14 P14_c03.jpg scan_box=1248,1992,1661,2127 size=700x229
2026-12-02 12:49:33 UTC  CROP  P15 P15_c01.jpg scan_box=701,2130,1011,2276 size=700x330
2026-12-02 12:49:34 UTC  CROP  P15 P15_c02.jpg scan_box=999,2126,1359,2240 size=700x222
2026-12-02 12:51:56 UTC  READINGS  places=15 letters=30 seen_sha256=794dd555dfef1da055f1feb8e44f8dd181a95deb3043e7fdce07d64bc2c61a5f
2026-12-02 12:53:33 UTC  CROP-REFUSED  P13 used=26 cap=26
2026-12-02 13:00:39 UTC  APPLY  places=15 changed=10 page_sha256=c5b15016bcdbadb52a24b19a42d22282951f97fac1e3c470ed19c977df3e39f1 answers_sha256=a63887946e8aca56471beac541af37ba70f0754192f73652a647f4b1842a748d unknown_commands=0
2026-12-02 13:00:40 UTC  DONE  all conditions hold
2026-12-02 13:03:20 UTC  DONE  all conditions hold
```
