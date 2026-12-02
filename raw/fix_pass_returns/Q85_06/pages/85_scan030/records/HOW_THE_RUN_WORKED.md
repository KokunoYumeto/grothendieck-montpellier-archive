# How the run worked: Q85_06_85_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_06_85_030

Page: cote 85, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:28 UTC  PLACES  places=30 pictures=8 his=0 placed_by_map=42
2026-12-02 08:39:43 UTC  CROP  P01 P01_c01.jpg scan_box=730,44,1001,132 size=700x227
2026-12-02 08:39:43 UTC  CROP  P02 P02_c01.jpg scan_box=1182,119,1337,165 size=700x208
2026-12-02 08:39:43 UTC  CROP  P04 P04_c01.jpg scan_box=724,246,852,309 size=700x345
2026-12-02 08:39:43 UTC  CROP  P05 P05_c01.jpg scan_box=1317,245,1495,321 size=700x299
2026-12-02 08:39:43 UTC  CROP  P06 P06_c01.jpg scan_box=1544,260,1659,329 size=700x420
2026-12-02 08:39:44 UTC  CROP  P07 P07_c01.jpg scan_box=1312,351,1497,415 size=700x242
2026-12-02 08:39:44 UTC  CROP  P08 P08_c01.jpg scan_box=407,420,809,485 size=700x113
2026-12-02 08:39:44 UTC  CROP  P09 P09_c01.jpg scan_box=288,503,384,570 size=700x489
2026-12-02 08:39:44 UTC  CROP  P10 P10_c01.jpg scan_box=383,504,491,561 size=700x369
2026-12-02 08:39:44 UTC  CROP  P12 P12_c01.jpg scan_box=1354,477,1589,582 size=700x313
2026-12-02 08:39:44 UTC  CROP  P13 P13_c01.jpg scan_box=301,545,860,637 size=700x115
2026-12-02 08:39:44 UTC  CROP  P14 P14_c01.jpg scan_box=851,553,1036,616 size=700x238
2026-12-02 08:39:45 UTC  CROP  P15 P15_c01.jpg scan_box=306,633,914,747 size=700x131
2026-12-02 08:39:45 UTC  CROP  P16 P16_c01.jpg scan_box=280,715,1067,791 size=700x68
2026-12-02 08:39:45 UTC  CROP  P18 P18_c01.jpg scan_box=1414,759,1679,848 size=700x235
2026-12-02 08:39:45 UTC  CROP  P20 P20_c01.jpg scan_box=1098,873,1680,951 size=700x94
2026-12-02 08:39:45 UTC  CROP  P22 P22_c01.jpg scan_box=1322,1009,1478,1096 size=700x390
2026-12-02 08:39:45 UTC  CROP  P24 P24_c01.jpg scan_box=738,1159,1420,1246 size=700x89
2026-12-02 08:39:45 UTC  CROP  P25 P25_c01.jpg scan_box=684,1259,961,1400 size=700x356
2026-12-02 08:39:46 UTC  CROP  P26 P26_c01.jpg scan_box=810,1414,917,1511 size=700x635
2026-12-02 08:39:46 UTC  CROP  P27 P27_c01.jpg scan_box=1194,1364,1659,1459 size=700x143
2026-12-02 08:39:46 UTC  CROP  P29 P29_c01.jpg scan_box=496,1582,574,1644 size=700x556
2026-12-02 08:39:46 UTC  CROP  P32 P32_c01.jpg scan_box=1521,1647,1652,1725 size=700x417
2026-12-02 08:39:46 UTC  CROP  P33 P33_c01.jpg scan_box=319,1735,544,1822 size=700x271
2026-12-02 08:39:46 UTC  CROP  P35 P35_c01.jpg scan_box=1332,1807,1573,1871 size=700x186
2026-12-02 08:39:47 UTC  CROP  P36 P36_c01.jpg scan_box=753,1884,917,1964 size=700x341
2026-12-02 08:39:47 UTC  CROP  P40 P40_c01.jpg scan_box=1345,2078,1519,2160 size=700x330
2026-12-02 08:39:47 UTC  CROP  P43 P43_c01.jpg scan_box=60,768,260,956 size=700x658
2026-12-02 08:39:47 UTC  CROP  P44 P44_c01.jpg scan_box=19,1811,385,1984 size=700x331
2026-12-02 08:39:47 UTC  CROP  P45 P45_c01.jpg scan_box=16,1934,389,2147 size=700x400
2026-12-02 08:41:55 UTC  READINGS  places=30 letters=58 seen_sha256=30549a8683d78d17e10f8888cd36ad725dc05cf195eb32e33d1f94663429fce1
2026-12-02 08:43:06 UTC  CROP  P08 P08_c02.jpg scan_box=833,432,1134,478 size=700x107
2026-12-02 08:43:06 UTC  CROP  P10 P10_c02.jpg scan_box=567,503,712,554 size=700x246
2026-12-02 08:43:07 UTC  CROP  P44 P44_c02.jpg scan_box=60,760,268,964 size=700x687 on=page.jpg
2026-12-02 08:43:07 UTC  CROP  P45 P45_c02.jpg scan_box=0,1764,436,2184 size=700x674 on=page.jpg
2026-12-02 08:46:51 UTC  APPLY  places=30 changed=14 page_sha256=165c9210d87570d8e5d7a9f6ccb746b56427261596b9e5f437bbc3c9a44a612c answers_sha256=84eb150b0a11e21712dd9dbdf60f74af57d38ad078d2b978fd7ff1b0c90dfa03 unknown_commands=0
2026-12-02 08:46:51 UTC  DONE  all conditions hold
2026-12-02 09:25:54 UTC  DONE  all conditions hold
2026-12-02 09:26:19 UTC  DONE  all conditions hold
```
