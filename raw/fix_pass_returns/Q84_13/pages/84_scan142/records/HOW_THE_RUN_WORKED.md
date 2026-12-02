# How the run worked: Q84_13_84_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_13_84_142

Page: cote 84, scan 142. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:01 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 11:54:45 UTC  CROP  P02 P02_c01.jpg scan_box=1131,49,1724,139 size=700x106
2026-12-02 11:54:46 UTC  CROP  P03 P03_c01.jpg scan_box=228,150,399,221 size=700x291
2026-12-02 11:54:46 UTC  CROP  P04 P04_c01.jpg scan_box=481,150,601,217 size=700x391
2026-12-02 11:54:46 UTC  CROP  P05 P05_c01.jpg scan_box=2076,170,2306,244 size=700x225
2026-12-02 11:54:47 UTC  CROP  P08 P08_c01.jpg scan_box=1395,254,1626,321 size=700x203
2026-12-02 11:54:47 UTC  CROP  P09 P09_c01.jpg scan_box=222,335,564,426 size=700x186
2026-12-02 11:54:48 UTC  CROP  P10 P10_c01.jpg scan_box=1165,343,1347,419 size=700x292
2026-12-02 11:54:48 UTC  CROP  P11 P11_c01.jpg scan_box=1598,349,1834,423 size=700x219
2026-12-02 11:54:48 UTC  CROP  P13 P13_c01.jpg scan_box=1077,423,1475,509 size=700x151
2026-12-02 11:54:48 UTC  CROP  P14 P14_c01.jpg scan_box=1853,436,2080,509 size=700x225
2026-12-02 11:54:48 UTC  CROP  P18 P18_c01.jpg scan_box=1511,568,1872,673 size=700x204
2026-12-02 11:54:49 UTC  CROP  P18 P18_c02.jpg scan_box=1821,624,2032,724 size=700x332
2026-12-02 11:54:49 UTC  CROP  P20 P20_c01.jpg scan_box=1394,740,1682,884 size=700x350
2026-12-02 11:54:49 UTC  CROP  P20 P20_c02.jpg scan_box=1468,876,1580,979 size=700x644
2026-12-02 11:54:49 UTC  CROP  P22 P22_c01.jpg scan_box=1063,1194,1344,1296 size=700x254
2026-12-02 11:54:50 UTC  CROP  P22 P22_c02.jpg scan_box=1691,1140,2075,1238 size=700x179
2026-12-02 11:54:50 UTC  CROP  P23 P23_c01.jpg scan_box=2042,719,2347,858 size=700x319 on=G03
2026-12-02 11:54:50 UTC  CROP  P24 P24_c01.jpg scan_box=1917,837,2360,1020 size=700x289 on=G03
2026-12-02 11:54:50 UTC  CROP  P25 P25_c01.jpg scan_box=1677,1341,2327,1554 size=700x229 on=G05
2026-12-02 11:56:51 UTC  READINGS  places=16 letters=31 seen_sha256=c5d5e9d41c504dbb6e1a59dbdafcf77cae7c9fd8516588d9b049bca38c793696
2026-12-02 11:58:47 UTC  CROP  P02 P02_c02.jpg scan_box=1141,60,1291,130 size=700x327
2026-12-02 11:58:47 UTC  CROP  P18 P18_c03.jpg scan_box=1286,575,1474,651 size=700x283
2026-12-02 11:58:47 UTC  CROP  P22 P22_c03.jpg scan_box=1802,1243,1982,1335 size=700x358
2026-12-02 11:58:47 UTC  CROP  P25 P25_c02.jpg scan_box=2043,1442,2335,1528 size=700x206 on=G05
2026-12-02 12:02:52 UTC  APPLY  places=16 changed=13 page_sha256=bca05a0b1aace522795c479926c26693504e4d0ddd2beaa08d18dfc6112afc85 answers_sha256=e32ecc0964e6f561ea5fdcca17070203e5745f1339ff2df11bd5d601f167ca07 unknown_commands=0
2026-12-02 12:02:52 UTC  DONE  all conditions hold
2026-12-02 12:16:24 UTC  DONE  all conditions hold
```
