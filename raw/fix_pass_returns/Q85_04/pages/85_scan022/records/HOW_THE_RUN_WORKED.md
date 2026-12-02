# How the run worked: Q85_04_85_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_04_85_022

Page: cote 85, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:37 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=26
2026-12-02 08:57:11 UTC  CROP  P01 P01_c01.jpg scan_box=553,76,617,147 size=631x700
2026-12-02 08:57:11 UTC  CROP  P02 P02_c01.jpg scan_box=564,182,1043,266 size=700x123
2026-12-02 08:57:11 UTC  CROP  P03 P03_c01.jpg scan_box=261,284,347,342 size=700x472
2026-12-02 08:57:12 UTC  CROP  P03 P03_c02.jpg scan_box=808,272,1286,364 size=700x135
2026-12-02 08:57:12 UTC  CROP  P04 P04_c01.jpg scan_box=517,442,650,528 size=700x453
2026-12-02 08:57:12 UTC  CROP  P05 P05_c01.jpg scan_box=659,389,926,478 size=700x233
2026-12-02 08:57:12 UTC  CROP  P06 P06_c01.jpg scan_box=1059,409,1481,515 size=700x176
2026-12-02 08:57:12 UTC  CROP  P07 P07_c01.jpg scan_box=712,532,922,607 size=700x250
2026-12-02 08:57:12 UTC  CROP  P08 P08_c01.jpg scan_box=658,732,790,799 size=700x355
2026-12-02 08:57:13 UTC  CROP  P10 P10_c01.jpg scan_box=815,874,1117,952 size=700x181
2026-12-02 08:57:13 UTC  CROP  P11 P11_c01.jpg scan_box=961,1156,1124,1271 size=700x494
2026-12-02 08:57:13 UTC  CROP  P12 P12_c01.jpg scan_box=1117,1295,1446,1380 size=700x181
2026-12-02 08:57:13 UTC  CROP  P13 P13_c01.jpg scan_box=911,1440,1028,1515 size=700x449
2026-12-02 08:57:13 UTC  CROP  P14 P14_c01.jpg scan_box=583,1562,807,1632 size=700x219
2026-12-02 08:57:13 UTC  CROP  P15 P15_c01.jpg scan_box=1092,1548,1211,1632 size=700x494
2026-12-02 08:57:14 UTC  CROP  P17 P17_c01.jpg scan_box=807,1616,907,1698 size=700x574
2026-12-02 08:57:14 UTC  CROP  P18 P18_c01.jpg scan_box=1357,1618,1555,1714 size=700x339
2026-12-02 08:57:14 UTC  CROP  P19 P19_c01.jpg scan_box=353,1787,448,1864 size=700x567
2026-12-02 08:57:14 UTC  CROP  P20 P20_c01.jpg scan_box=1041,1769,1132,1834 size=700x500
2026-12-02 08:57:14 UTC  CROP  P21 P21_c01.jpg scan_box=1304,1727,1391,1804 size=700x620
2026-12-02 08:57:15 UTC  CROP  P22 P22_c01.jpg scan_box=1099,1841,1223,1913 size=700x406
2026-12-02 08:57:15 UTC  CROP  P24 P24_c01.jpg scan_box=337,1998,461,2084 size=700x485
2026-12-02 08:57:15 UTC  CROP  P25 P25_c01.jpg scan_box=1341,1946,1566,2047 size=700x314
2026-12-02 08:57:15 UTC  CROP  P26 P26_c01.jpg scan_box=832,2070,1046,2164 size=700x307
2026-12-02 08:57:15 UTC  CROP  P27 P27_c01.jpg scan_box=41,460,295,722 size=679x700 on=G01
2026-12-02 08:58:58 UTC  CROP  P12 P12_c02.jpg scan_box=1206,1314,1269,1357 size=700x478
2026-12-02 08:59:39 UTC  READINGS  places=25 letters=49 seen_sha256=42270bee58e220d64bf2dc73c1e412cdf1a5bdb0b2dfb5f90075792b182a8bb9
2026-12-02 09:01:00 UTC  CROP  P10 P10_c02.jpg scan_box=319,1198,391,1290 size=548x700
2026-12-02 09:01:00 UTC  CROP  P17 P17_c02.jpg scan_box=855,1660,975,1724 size=700x373
2026-12-02 09:01:56 UTC  CROP  X01 X01_c01.jpg scan_box=321,1214,389,1284 size=680x700 on=G02
2026-12-02 09:04:00 UTC  APPLY  places=25 changed=12 page_sha256=c76ac7b9e2fcf1df1776d0304e8e99852201701207de5bae7312ffe46fb27af6 answers_sha256=1a297f5574f308b3d2fce117a9a4b770eaebc9e08ee06c9c0ac45afbfe3ae94e unknown_commands=0
2026-12-02 09:04:00 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
