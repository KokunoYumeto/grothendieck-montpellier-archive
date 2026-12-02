# How the run worked: Q122_03_122_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_03_122_030

Page: cote 122, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:14 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=14
2026-12-02 11:59:07 UTC  CROP  P01 P01_c01.jpg scan_box=714,241,1100,303 size=700x112
2026-12-02 11:59:07 UTC  CROP  P02 P02_c01.jpg scan_box=359,579,503,698 size=700x578 on=G03
2026-12-02 11:59:07 UTC  CROP  P02 P02_c02.jpg scan_box=349,780,518,837 size=700x236 on=G03
2026-12-02 11:59:08 UTC  CROP  P03 P03_c01.jpg scan_box=983,481,1149,550 size=700x291 on=G02
2026-12-02 11:59:08 UTC  CROP  P04 P04_c01.jpg scan_box=1206,575,1395,657 size=700x304
2026-12-02 11:59:08 UTC  CROP  P05 P05_c01.jpg scan_box=703,1107,929,1185 size=700x242
2026-12-02 11:59:08 UTC  CROP  P05 P05_c02.jpg scan_box=968,1168,1110,1302 size=700x661
2026-12-02 11:59:08 UTC  CROP  P06 P06_c01.jpg scan_box=709,1381,889,1470 size=700x346
2026-12-02 11:59:08 UTC  CROP  P07 P07_c01.jpg scan_box=1020,1372,1192,1448 size=700x309
2026-12-02 11:59:09 UTC  CROP  P08 P08_c01.jpg scan_box=1201,1366,1371,1439 size=700x301
2026-12-02 11:59:09 UTC  CROP  P09 P09_c01.jpg scan_box=368,1495,586,1562 size=700x215
2026-12-02 11:59:09 UTC  CROP  P09 P09_c02.jpg scan_box=890,1468,1054,1521 size=700x226
2026-12-02 11:59:09 UTC  CROP  P10 P10_c01.jpg scan_box=810,1559,1011,1628 size=700x240
2026-12-02 11:59:09 UTC  CROP  P11 P11_c01.jpg scan_box=712,1735,912,1815 size=700x280
2026-12-02 11:59:09 UTC  CROP  P12 P12_c01.jpg scan_box=1243,1715,1476,1802 size=700x261
2026-12-02 11:59:09 UTC  CROP  P13 P13_c01.jpg scan_box=422,1878,698,1992 size=700x289
2026-12-02 11:59:10 UTC  CROP  P13 P13_c02.jpg scan_box=1111,1852,1385,1965 size=700x289
2026-12-02 11:59:10 UTC  CROP  P13 P13_c03.jpg scan_box=1560,1825,1712,1918 size=700x428
2026-12-02 11:59:10 UTC  CROP  P14 P14_c01.jpg scan_box=419,2087,668,2155 size=700x191
2026-12-02 11:59:10 UTC  CROP  P15 P15_c01.jpg scan_box=1063,140,1509,218 size=700x122 on=G01
2026-12-02 11:59:10 UTC  CROP  P17 P17_c01.jpg scan_box=1173,1514,1711,1728 size=700x278 on=G05
2026-12-02 12:00:13 UTC  CROP  X01 X01_c01.jpg scan_box=1578,209,1717,272 size=700x317 on=G01
2026-12-02 12:01:01 UTC  READINGS  places=16 letters=30 seen_sha256=64b20735eb5cfd06cf6a49f43111a48bb3c4e5124df81054958051950190384d
2026-12-02 12:04:01 UTC  APPLY  places=16 changed=10 page_sha256=7426b74b5d47670f43a03b4f2e47950fff40846e3861c43fdd0c61153406351e answers_sha256=b7eec99eb313046c56749c057834f5d343241d92df652dd2127f551e2bb2223b unknown_commands=5
2026-12-02 12:04:01 UTC  DONE  all conditions hold
2026-12-02 12:11:51 UTC  APPLY  places=16 changed=10 page_sha256=ad6cc8e64c83ae26403bad8c84a32fd141aaeec62532b0d507f6e75df1377fc3 answers_sha256=724dad3fd3699ca0bb308738650bf3db6758bd0d7ddb533dc9d0037dbf8fd493 unknown_commands=0
2026-12-02 12:11:51 UTC  DONE  all conditions hold
2026-12-02 12:24:27 UTC  APPLY  places=16 changed=10 page_sha256=ad6cc8e64c83ae26403bad8c84a32fd141aaeec62532b0d507f6e75df1377fc3 answers_sha256=e075f381a97da9b7fbf90ea90d7c8b97d6d5210154f8f0a3e449865d93636e2e unknown_commands=0
2026-12-02 12:24:27 UTC  DONE  all conditions hold
2026-12-02 12:25:25 UTC  DONE  all conditions hold
```
