# How the run worked: Q59_01_59_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q59_01_59_011

Page: cote 59, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:50:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:37 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=34
2026-12-02 09:07:26 UTC  CROP  P01 P01_c01.jpg scan_box=938,69,1143,127 size=700x198
2026-12-02 09:07:26 UTC  CROP  P02 P02_c01.jpg scan_box=904,111,1440,191 size=700x104
2026-12-02 09:07:27 UTC  CROP  P03 P03_c01.jpg scan_box=220,216,404,298 size=700x312
2026-12-02 09:07:27 UTC  CROP  P04 P04_c01.jpg scan_box=1078,189,1226,272 size=700x393
2026-12-02 09:07:27 UTC  CROP  P05 P05_c01.jpg scan_box=685,269,798,317 size=700x297
2026-12-02 09:07:27 UTC  CROP  P08 P08_c01.jpg scan_box=1266,264,1608,369 size=700x215
2026-12-02 09:07:27 UTC  CROP  P09 P09_c01.jpg scan_box=494,300,721,379 size=700x244
2026-12-02 09:07:28 UTC  CROP  P09 P09_c02.jpg scan_box=814,299,927,363 size=700x396
2026-12-02 09:07:28 UTC  CROP  P10 P10_c01.jpg scan_box=501,395,605,468 size=700x491
2026-12-02 09:07:28 UTC  CROP  P11 P11_c01.jpg scan_box=819,393,1008,458 size=700x241
2026-12-02 09:07:28 UTC  CROP  P12 P12_c01.jpg scan_box=1013,381,1397,450 size=700x126
2026-12-02 09:07:28 UTC  CROP  P13 P13_c01.jpg scan_box=875,461,1031,533 size=700x323
2026-12-02 09:07:28 UTC  CROP  P15 P15_c01.jpg scan_box=268,565,442,657 size=700x370
2026-12-02 09:07:29 UTC  CROP  P15 P15_c02.jpg scan_box=544,547,814,655 size=700x280
2026-12-02 09:07:29 UTC  CROP  P15 P15_c03.jpg scan_box=1313,554,1517,641 size=700x299
2026-12-02 09:07:29 UTC  CROP  P17 P17_c01.jpg scan_box=407,813,480,868 size=700x527
2026-12-02 09:07:29 UTC  CROP  P18 P18_c01.jpg scan_box=401,837,907,899 size=700x86
2026-12-02 09:07:29 UTC  CROP  P19 P19_c01.jpg scan_box=644,888,753,946 size=700x372
2026-12-02 09:07:30 UTC  CROP  P24 P24_c01.jpg scan_box=1332,1164,1633,1271 size=700x249
2026-12-02 09:07:30 UTC  CROP  P27 P27_c01.jpg scan_box=794,1473,926,1524 size=700x270
2026-12-02 09:07:30 UTC  CROP  P28 P28_c01.jpg scan_box=293,1550,742,1629 size=700x123
2026-12-02 09:07:30 UTC  CROP  P30 P30_c01.jpg scan_box=1377,1665,1606,1777 size=700x342
2026-12-02 09:07:30 UTC  CROP  P31 P31_c01.jpg scan_box=308,1824,1035,1905 size=700x78
2026-12-02 09:07:31 UTC  CROP  P33 P33_c01.jpg scan_box=1020,1946,1463,2008 size=700x98
2026-12-02 09:07:31 UTC  CROP  P34 P34_c01.jpg scan_box=1265,1928,1606,1982 size=700x111
2026-12-02 09:07:31 UTC  CROP  P35 P35_c01.jpg scan_box=27,274,289,547 size=672x700
2026-12-02 09:08:10 UTC  CROP  P08 P08_c02.jpg scan_box=1292,304,1423,366 size=700x331
2026-12-02 09:08:10 UTC  CROP  P19 P19_c02.jpg scan_box=246,880,612,954 size=700x142
2026-12-02 09:08:10 UTC  CROP  P35 P35_c02.jpg scan_box=15,289,492,663 size=700x549 on=page.jpg
2026-12-02 09:09:36 UTC  READINGS  places=26 letters=52 seen_sha256=0597a6af69ab9bdf974b70da044aca2ceb75f09754343790dc4af4412df2eb6f
2026-12-02 09:11:07 UTC  CROP  P26 P26_c01.jpg scan_box=569,1454,793,1542 size=700x275
2026-12-02 09:12:52 UTC  APPLY  places=26 changed=10 page_sha256=41a9c2c253f741989a408212a02e7ec8d637c9b363b37486b0f7c2160eb7c6de answers_sha256=3e75506efaa70a8040e0934841945d41d6363ee5a920197351cbc59fbd5e7522 unknown_commands=0
2026-12-02 09:12:53 UTC  DONE  all conditions hold
2026-12-02 09:42:01 UTC  APPLY  places=26 changed=10 page_sha256=85850c8534236c09f44877bdc25d064cab034a957a91a7ba6f5301aafeae8194 answers_sha256=a6b3009b66909c5414352ae50f050355f5ec91ef26eccfb46cd4188675ebb2e3 unknown_commands=0
2026-12-02 09:42:01 UTC  DONE  all conditions hold
2026-12-02 09:46:32 UTC  DONE  all conditions hold
2026-12-02 09:50:03 UTC  DONE  all conditions hold
```
