# How the run worked: Q87_04_87_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_04_87_024

Page: cote 87, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:19 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=27
2026-12-02 12:47:08 UTC  CROP  P01 P01_c01.jpg scan_box=722,124,1333,222 size=700x112
2026-12-02 12:47:09 UTC  CROP  P02 P02_c01.jpg scan_box=778,171,997,220 size=700x157
2026-12-02 12:47:09 UTC  CROP  P03 P03_c01.jpg scan_box=1336,162,1539,241 size=700x272
2026-12-02 12:47:09 UTC  CROP  P04 P04_c01.jpg scan_box=1248,531,1516,605 size=700x193
2026-12-02 12:47:10 UTC  CROP  P06 P06_c01.jpg scan_box=739,797,999,898 size=700x272
2026-12-02 12:47:10 UTC  CROP  P07 P07_c01.jpg scan_box=269,916,342,991 size=681x700
2026-12-02 12:47:10 UTC  CROP  P08 P08_c01.jpg scan_box=377,914,514,989 size=700x383
2026-12-02 12:47:11 UTC  CROP  P09 P09_c01.jpg scan_box=455,1030,551,1103 size=700x532
2026-12-02 12:47:11 UTC  CROP  P10 P10_c01.jpg scan_box=617,1021,727,1097 size=700x484
2026-12-02 12:47:11 UTC  CROP  P11 P11_c01.jpg scan_box=828,1022,1114,1100 size=700x191
2026-12-02 12:47:11 UTC  CROP  P12 P12_c01.jpg scan_box=1513,990,1656,1120 size=700x636
2026-12-02 12:47:12 UTC  CROP  P13 P13_c01.jpg scan_box=1066,1108,1365,1224 size=700x272
2026-12-02 12:47:12 UTC  CROP  P16 P16_c01.jpg scan_box=839,1456,931,1538 size=700x624
2026-12-02 12:47:12 UTC  CROP  P17 P17_c01.jpg scan_box=984,1399,1401,1553 size=700x259
2026-12-02 12:47:13 UTC  CROP  P18 P18_c01.jpg scan_box=1210,1578,1361,1688 size=700x510
2026-12-02 12:47:14 UTC  CROP  P19 P19_c01.jpg scan_box=331,1813,485,1890 size=700x350
2026-12-02 12:47:14 UTC  CROP  P20 P20_c01.jpg scan_box=438,1808,730,1897 size=700x213
2026-12-02 12:47:14 UTC  CROP  P21 P21_c01.jpg scan_box=741,1880,969,1977 size=700x298
2026-12-02 12:47:15 UTC  CROP  P22 P22_c01.jpg scan_box=319,2031,527,2153 size=700x411
2026-12-02 12:47:15 UTC  CROP  P23 P23_c01.jpg scan_box=802,2022,1006,2100 size=700x268
2026-12-02 12:47:15 UTC  CROP  P24 P24_c01.jpg scan_box=1050,2017,1302,2096 size=700x219
2026-12-02 12:47:16 UTC  CROP  P27 P27_c01.jpg scan_box=1301,2116,1560,2197 size=700x219
2026-12-02 12:49:07 UTC  CROP  P14 P14_c01.jpg scan_box=296,1216,609,1293 size=700x172
2026-12-02 12:49:39 UTC  READINGS  places=23 letters=45 seen_sha256=e70295459d8e14a62680c739a63d13d4142bf23819934fd3ccbaff0ddf5b94ac
2026-12-02 12:51:45 UTC  CROP  X01 X01_c01.jpg scan_box=531,1913,742,2023 size=700x365 on=G06
2026-12-02 12:51:46 UTC  CROP  X02 X02_c01.jpg scan_box=865,1691,1138,1762 size=700x182 on=G04
2026-12-02 12:54:56 UTC  APPLY  places=23 changed=9 page_sha256=d70fb8d6f96cbaee90ca24089c45c281deb9bebb1a9d3678e754a4cf7231146c answers_sha256=8622e13ba2ca7ecd4d4bf6ffefd185c4534bde8dd6ecf521f50e0708417468d3 unknown_commands=0
2026-12-02 12:54:56 UTC  DONE  all conditions hold
2026-12-02 13:11:08 UTC  DONE  all conditions hold
```
