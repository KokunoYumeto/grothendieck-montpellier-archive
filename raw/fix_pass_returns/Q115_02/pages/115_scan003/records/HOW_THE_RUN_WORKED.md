# How the run worked: Q115_02_115_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_02_115_003

Page: cote 115, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:44:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:13 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=15
2026-12-02 09:01:36 UTC  CROP  P01 P01_c01.jpg scan_box=171,27,627,233 size=700x316
2026-12-02 09:01:36 UTC  CROP  P01 P01_c02.jpg scan_box=717,29,1218,173 size=700x201
2026-12-02 09:01:36 UTC  CROP  P02 P02_c01.jpg scan_box=2570,25,2992,183 size=700x262
2026-12-02 09:01:36 UTC  CROP  P03 P03_c01.jpg scan_box=354,328,606,425 size=700x269
2026-12-02 09:01:36 UTC  CROP  P04 P04_c01.jpg scan_box=750,238,1103,385 size=700x292
2026-12-02 09:01:36 UTC  CROP  P05 P05_c01.jpg scan_box=313,375,917,541 size=700x192
2026-12-02 09:01:36 UTC  CROP  P05 P05_c02.jpg scan_box=995,383,1403,546 size=700x280
2026-12-02 09:01:37 UTC  CROP  P06 P06_c01.jpg scan_box=154,517,680,711 size=700x258
2026-12-02 09:01:37 UTC  CROP  P07 P07_c01.jpg scan_box=2298,1811,2869,2180 size=700x452 on=page.jpg
2026-12-02 09:01:37 UTC  CROP  P08 P08_c01.jpg scan_box=2054,2076,2189,2185 size=700x565 on=page.jpg
2026-12-02 09:01:37 UTC  CROP  P09 P09_c01.jpg scan_box=1971,2076,2080,2180 size=700x668 on=page.jpg
2026-12-02 09:01:37 UTC  CROP  P10 P10_c01.jpg scan_box=1763,2071,1883,2180 size=700x636 on=page.jpg
2026-12-02 09:01:37 UTC  CROP  P11 P11_c01.jpg scan_box=1649,2071,1764,2180 size=700x663 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P12 P12_c01.jpg scan_box=1685,1790,1909,1988 size=700x619 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P13 P13_c01.jpg scan_box=2168,1458,2858,1760 size=700x306 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P13 P13_c02.jpg scan_box=2152,1157,2864,1485 size=700x322 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P14 P14_c01.jpg scan_box=1348,1277,1925,1781 size=700x611 on=page.jpg
2026-12-02 09:01:38 UTC  CROP  P15 P15_c01.jpg scan_box=518,1469,1240,1973 size=700x489 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P16 P16_c01.jpg scan_box=923,1090,1198,1251 size=700x410 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P17 P17_c01.jpg scan_box=964,545,1328,711 size=700x319 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P18 P18_c01.jpg scan_box=819,986,1333,1454 size=700x637 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P19 P19_c01.jpg scan_box=2272,1090,2895,1204 size=700x128 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P20 P20_c01.jpg scan_box=2090,363,2952,498 size=700x110 on=page.jpg
2026-12-02 09:01:39 UTC  CROP  P21 P21_c01.jpg scan_box=2339,747,2931,862 size=700x136 on=page.jpg
2026-12-02 09:01:40 UTC  CROP  P22 P22_c01.jpg scan_box=83,1588,446,1739 size=700x291 on=page.jpg
2026-12-02 09:01:40 UTC  CROP  P23 P23_c01.jpg scan_box=83,1479,446,1620 size=700x272 on=page.jpg
2026-12-02 09:03:24 UTC  CROP  P15 P15_c02.jpg scan_box=394,1541,654,1781 size=700x646 on=page.jpg
2026-12-02 09:03:25 UTC  CROP  P17 P17_c02.jpg scan_box=643,721,903,877 size=700x420 on=page.jpg
2026-12-02 09:03:25 UTC  CROP  P20 P20_c02.jpg scan_box=1764,980,1977,1034 size=700x177 on=G03
2026-12-02 09:03:25 UTC  CROP  P21 P21_c02.jpg scan_box=2642,558,2840,613 size=700x194 on=G01
2026-12-02 09:04:34 UTC  READINGS  places=23 letters=44 seen_sha256=38ab8b87df0e2eb90fb5b49ef08aecf66ab4a01e3f389e0466246b9bd061696b
2026-12-02 09:05:52 UTC  CROP  P04 P04_c02.jpg scan_box=200,390,301,490 size=700x693
2026-12-02 09:05:52 UTC  CROP  P22 P22_c02.jpg scan_box=1561,1640,1650,1760 size=519x700 on=page.jpg
2026-12-02 09:08:19 UTC  CROP  X01 X01_c01.jpg scan_box=2297,857,2614,902 size=700x99 on=G03
2026-12-02 09:08:19 UTC  CROP  X02 X02_c01.jpg scan_box=2336,736,2638,773 size=700x86 on=G02
2026-12-02 09:08:20 UTC  CROP  X03 X03_c01.jpg scan_box=2279,426,2622,483 size=700x116 on=G01
2026-12-02 09:10:19 UTC  APPLY  places=23 changed=15 page_sha256=de3434e62e8fe1e7ab0c0412cc8c6b8821a85901844dec615e05bb33ef44ebdd answers_sha256=246d942810bb83932c61b37c3efe593a9d75c7a5b87b9ed9058311e5bcfd3e2f unknown_commands=0
2026-12-02 09:10:19 UTC  DONE  all conditions hold
2026-12-02 09:44:56 UTC  DONE  all conditions hold
```
