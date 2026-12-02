# How the run worked: Q138_10_138_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_10_138_062

Page: cote 138, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:55 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=21
2026-12-02 13:09:49 UTC  CROP  P01 P01_c01.jpg scan_box=1073,139,1281,257 size=700x397
2026-12-02 13:09:49 UTC  CROP  P01 P01_c02.jpg scan_box=868,236,1109,321 size=700x247
2026-12-02 13:09:49 UTC  CROP  P02 P02_c01.jpg scan_box=278,564,1001,682 size=700x114
2026-12-02 13:09:49 UTC  CROP  P03 P03_c01.jpg scan_box=977,789,1279,945 size=700x362
2026-12-02 13:09:50 UTC  CROP  P04 P04_c01.jpg scan_box=1507,798,1596,872 size=700x582
2026-12-02 13:09:50 UTC  CROP  P05 P05_c01.jpg scan_box=1378,861,1499,936 size=700x434
2026-12-02 13:09:50 UTC  CROP  P06 P06_c01.jpg scan_box=1506,884,1628,943 size=700x339
2026-12-02 13:09:50 UTC  CROP  P07 P07_c01.jpg scan_box=857,963,943,1021 size=700x472
2026-12-02 13:09:50 UTC  CROP  P08 P08_c01.jpg scan_box=1234,942,1544,1021 size=700x178
2026-12-02 13:09:50 UTC  CROP  P09 P09_c01.jpg scan_box=270,988,718,1040 size=700x81
2026-12-02 13:09:51 UTC  CROP  P10 P10_c01.jpg scan_box=250,1031,582,1131 size=700x211
2026-12-02 13:09:51 UTC  CROP  P12 P12_c01.jpg scan_box=875,1281,1297,1385 size=700x173
2026-12-02 13:09:51 UTC  CROP  P12 P12_c02.jpg scan_box=956,1379,1099,1468 size=700x436
2026-12-02 13:09:51 UTC  CROP  P12 P12_c03.jpg scan_box=1133,1402,1633,1490 size=700x123
2026-12-02 13:09:51 UTC  CROP  P13 P13_c01.jpg scan_box=296,1513,984,1604 size=700x93
2026-12-02 13:09:52 UTC  CROP  P14 P14_c01.jpg scan_box=871,1596,1067,1671 size=700x268
2026-12-02 13:09:52 UTC  CROP  P15 P15_c01.jpg scan_box=1156,1587,1230,1656 size=700x653
2026-12-02 13:09:52 UTC  CROP  P16 P16_c01.jpg scan_box=1552,1590,1662,1677 size=700x554 on=G04
2026-12-02 13:09:52 UTC  CROP  P17 P17_c01.jpg scan_box=1156,1655,1660,1753 size=700x136
2026-12-02 13:09:52 UTC  CROP  P18 P18_c01.jpg scan_box=246,2057,330,2147 size=653x700
2026-12-02 13:09:52 UTC  CROP  P19 P19_c01.jpg scan_box=141,1853,216,1940 size=603x700
2026-12-02 13:09:53 UTC  CROP  P20 P20_c01.jpg scan_box=128,1786,222,1855 size=700x514
2026-12-02 13:09:53 UTC  CROP  P21 P21_c01.jpg scan_box=439,1853,521,1936 size=692x700
2026-12-02 13:09:53 UTC  CROP  P22 P22_c01.jpg scan_box=567,1866,747,1947 size=700x315
2026-12-02 13:09:53 UTC  CROP  P23 P23_c01.jpg scan_box=951,1822,1184,1942 size=700x361
2026-12-02 13:09:53 UTC  CROP  X01 X01_c01.jpg scan_box=712,1046,1304,1154 size=700x128 on=G02
2026-12-02 13:12:15 UTC  READINGS  places=23 letters=42 seen_sha256=1b595f5e2380be211cc9da53e9bf80eb6aaa4862f104f0ed9b2e96426521e17d
2026-12-02 13:16:06 UTC  CROP  P17 P17_c02.jpg scan_box=1357,1658,1610,1713 size=700x152
2026-12-02 13:22:24 UTC  APPLY  places=23 changed=13 page_sha256=47ec3022c61e32b1dbce899244fc82adee70153e124826105183a6bcfde08bb9 answers_sha256=d54129f6cda010bae5159c5882874e50a53b169c31e2bb455e4876c282dd982e unknown_commands=0
2026-12-02 13:22:24 UTC  DONE  all conditions hold
2026-12-02 13:25:20 UTC  DONE  all conditions hold
2026-12-02 13:26:29 UTC  DONE  all conditions hold
```
