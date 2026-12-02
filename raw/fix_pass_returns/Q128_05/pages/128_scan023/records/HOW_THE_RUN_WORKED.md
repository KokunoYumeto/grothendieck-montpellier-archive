# How the run worked: Q128_05_128_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_05_128_023

Page: cote 128, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:24 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-02 11:32:17 UTC  CROP  P01 P01_c01.jpg scan_box=480,76,582,148 size=700x494
2026-12-02 11:32:18 UTC  CROP  P02 P02_c01.jpg scan_box=1322,112,1628,178 size=700x151
2026-12-02 11:32:18 UTC  CROP  P05 P05_c01.jpg scan_box=1437,568,1683,648 size=700x228
2026-12-02 11:32:18 UTC  CROP  P05 P05_c02.jpg scan_box=1361,644,1684,769 size=700x271
2026-12-02 11:32:18 UTC  CROP  P06 P06_c01.jpg scan_box=1051,814,1149,876 size=700x443
2026-12-02 11:32:18 UTC  CROP  P07 P07_c01.jpg scan_box=1292,811,1434,869 size=700x286
2026-12-02 11:32:18 UTC  CROP  P08 P08_c01.jpg scan_box=1124,866,1254,960 size=700x506
2026-12-02 11:32:19 UTC  CROP  P09 P09_c01.jpg scan_box=1377,851,1676,954 size=700x241
2026-12-02 11:32:19 UTC  CROP  P10 P10_c01.jpg scan_box=566,971,925,1051 size=700x156
2026-12-02 11:32:19 UTC  CROP  P11 P11_c01.jpg scan_box=1412,971,1640,1029 size=700x178
2026-12-02 11:32:19 UTC  CROP  P12 P12_c01.jpg scan_box=1518,939,1648,1025 size=700x463
2026-12-02 11:32:19 UTC  CROP  P15 P15_c01.jpg scan_box=932,1070,1026,1123 size=700x395
2026-12-02 11:32:19 UTC  CROP  P17 P17_c01.jpg scan_box=1331,1167,1423,1231 size=700x487
2026-12-02 11:32:19 UTC  CROP  P19 P19_c01.jpg scan_box=559,1372,769,1456 size=700x280
2026-12-02 11:32:20 UTC  CROP  P21 P21_c01.jpg scan_box=1000,1581,1219,1651 size=700x224
2026-12-02 11:32:20 UTC  CROP  P21 P21_c02.jpg scan_box=1053,1666,1417,1768 size=700x196
2026-12-02 11:32:20 UTC  CROP  P22 P22_c01.jpg scan_box=490,1835,805,1913 size=700x173
2026-12-02 11:32:20 UTC  CROP  P23 P23_c01.jpg scan_box=840,1826,924,1895 size=700x575
2026-12-02 11:32:20 UTC  CROP  P24 P24_c01.jpg scan_box=357,1963,770,2034 size=700x120
2026-12-02 11:32:21 UTC  CROP  P24 P24_c02.jpg scan_box=1097,1956,1604,2014 size=700x80
2026-12-02 11:32:21 UTC  CROP  P24 P24_c03.jpg scan_box=1007,2056,1607,2116 size=700x70
2026-12-02 11:34:08 UTC  READINGS  places=18 letters=36 seen_sha256=63cfb1a33d5cc8e4ec4992a6c596196607baa64592149b0879c397c89f0966bd
2026-12-02 11:36:51 UTC  APPLY  places=18 changed=4 page_sha256=8e9ce960c9d6934d290bed35d3ac94d0afcdef2853488e0220467d18c16fa280 answers_sha256=6181289b732026704ca6a0a8e7c14c6e4d4d3b2b18aaf5b77604a4cc96dd16a7 unknown_commands=0
2026-12-02 11:36:51 UTC  DONE  all conditions hold
2026-12-02 12:05:40 UTC  APPLY  places=18 changed=4 page_sha256=8e9ce960c9d6934d290bed35d3ac94d0afcdef2853488e0220467d18c16fa280 answers_sha256=cacfbd4e67ccce4b4ce31295897e1be568e350196707f0e9de9c55e24f5ba511 unknown_commands=0
2026-12-02 12:05:41 UTC  DONE  all conditions hold
2026-12-02 12:10:22 UTC  DONE  all conditions hold
```
