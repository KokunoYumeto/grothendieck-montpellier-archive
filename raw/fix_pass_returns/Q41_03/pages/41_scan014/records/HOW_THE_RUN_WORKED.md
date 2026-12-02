# How the run worked: Q41_03_41_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_03_41_014

Page: cote 41, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 10:13:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:52:27 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=16
2026-12-02 09:55:21 UTC  CROP  P01 P01_c01.jpg scan_box=30,38,141,164 size=617x700 on=page.jpg
2026-12-02 09:55:21 UTC  CROP  P02 P02_c01.jpg scan_box=748,25,1214,225 size=700x300 on=G01
2026-12-02 09:55:21 UTC  CROP  P02 P02_c02.jpg scan_box=479,302,969,415 size=700x161
2026-12-02 09:55:22 UTC  CROP  P03 P03_c01.jpg scan_box=332,770,526,857 size=700x314
2026-12-02 09:55:22 UTC  CROP  P04 P04_c01.jpg scan_box=781,799,1026,897 size=700x280
2026-12-02 09:55:22 UTC  CROP  P04 P04_c02.jpg scan_box=957,889,1334,1018 size=700x240
2026-12-02 09:55:22 UTC  CROP  P05 P05_c01.jpg scan_box=644,1071,824,1156 size=700x331 on=G04
2026-12-02 09:55:22 UTC  CROP  P05 P05_c02.jpg scan_box=1265,1101,1438,1195 size=700x380 on=G04
2026-12-02 09:55:22 UTC  CROP  P06 P06_c01.jpg scan_box=528,1508,816,1708 size=700x486
2026-12-02 09:55:23 UTC  CROP  P06 P06_c02.jpg scan_box=590,1813,743,1881 size=700x311 on=G05
2026-12-02 09:55:23 UTC  CROP  P07 P07_c01.jpg scan_box=927,1493,1099,1595 size=700x415
2026-12-02 09:55:23 UTC  CROP  P08 P08_c01.jpg scan_box=1103,1493,1367,1681 size=700x498
2026-12-02 09:55:23 UTC  CROP  P09 P09_c01.jpg scan_box=588,1903,859,1980 size=700x199
2026-12-02 09:55:23 UTC  CROP  P10 P10_c01.jpg scan_box=1101,1874,1366,1974 size=700x264
2026-12-02 09:55:23 UTC  CROP  P11 P11_c01.jpg scan_box=1467,1926,1589,1999 size=700x419
2026-12-02 09:55:24 UTC  CROP  P12 P12_c01.jpg scan_box=509,1966,868,2037 size=700x138
2026-12-02 09:55:24 UTC  CROP  P13 P13_c01.jpg scan_box=598,2016,899,2091 size=700x174
2026-12-02 09:55:24 UTC  CROP  P14 P14_c01.jpg scan_box=1109,2006,1391,2080 size=700x184
2026-12-02 09:55:24 UTC  CROP  P15 P15_c01.jpg scan_box=1466,2004,1518,2071 size=543x700
2026-12-02 09:55:24 UTC  CROP  P16 P16_c01.jpg scan_box=1457,2062,1593,2138 size=700x391
2026-12-02 09:55:24 UTC  CROP  P18 P18_c01.jpg scan_box=55,2024,360,2137 size=700x259 on=G05
2026-12-02 09:55:25 UTC  CROP  P19 P19_c01.jpg scan_box=532,2084,987,2140 size=700x86 on=G05
2026-12-02 09:55:25 UTC  CROP  P19 P19_c02.jpg scan_box=978,2076,1446,2139 size=700x94 on=G05
2026-12-02 09:58:46 UTC  READINGS  places=18 letters=34 seen_sha256=c7829c9b25536742679a086fcc55feddd1e46b2c39306ba5d5bd3cd2e8ac9d41
2026-12-02 10:00:41 UTC  CROP  P18 P18_c02.jpg scan_box=187,2072,347,2150 size=700x341 on=G05
2026-12-02 10:00:41 UTC  CROP  P19 P19_c03.jpg scan_box=1108,2084,1443,2149 size=700x136 on=G05
2026-12-02 10:11:54 UTC  APPLY  places=18 changed=5 page_sha256=81569b538c1ec62d23d73809e0de91083f657779d39dab7d1cee1d9043d175d5 answers_sha256=db1637d077e43deaf2edc4e9186d675e394bcbf1476cf6a2b52dd1589051e53e unknown_commands=0
2026-12-02 10:11:54 UTC  DONE  all conditions hold
2026-12-02 10:13:44 UTC  DONE  all conditions hold
```
