# How the run worked: FIXA62_83_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA62_83_046

Page: cote 83, scan 46. Written by tools/done.py from out/progress.log, 2026-12-01 15:55:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:07 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=7
2026-12-01 15:17:38 UTC  CROP  P01 P01_c01.jpg scan_box=288,188,424,306 size=700x607
2026-12-01 15:17:39 UTC  CROP  P04 P04_c01.jpg scan_box=1188,385,1578,473 size=700x158
2026-12-01 15:17:40 UTC  CROP  P05 P05_c01.jpg scan_box=237,592,438,704 size=700x390
2026-12-01 15:17:41 UTC  CROP  P05 P05_c02.jpg scan_box=527,584,736,710 size=700x422
2026-12-01 15:17:41 UTC  CROP  P05 P05_c03.jpg scan_box=819,585,1085,716 size=700x345
2026-12-01 15:17:42 UTC  CROP  P06 P06_c01.jpg scan_box=1335,559,1513,728 size=700x665 on=G02
2026-12-01 15:17:42 UTC  CROP  P07 P07_c01.jpg scan_box=1340,545,1483,606 size=700x299 on=G02
2026-12-01 15:17:43 UTC  CROP  P08 P08_c01.jpg scan_box=1352,609,1500,719 size=700x520 on=G02
2026-12-01 15:17:43 UTC  CROP  P09 P09_c01.jpg scan_box=1375,625,1488,694 size=700x427 on=G02
2026-12-01 15:17:44 UTC  CROP  P12 P12_c01.jpg scan_box=1187,1211,1422,1297 size=700x256
2026-12-01 15:17:44 UTC  CROP  P14 P14_c01.jpg scan_box=21,1509,521,1587 size=700x109
2026-12-01 15:17:46 UTC  CROP  P15 P15_c01.jpg scan_box=504,1571,914,1750 size=700x306
2026-12-01 15:17:47 UTC  CROP  P15 P15_c02.jpg scan_box=766,1777,948,1888 size=700x427
2026-12-01 15:17:50 UTC  CROP  P15 P15_c03.jpg scan_box=884,1564,1311,1678 size=700x187
2026-12-01 15:17:51 UTC  CROP  P18 P18_c01.jpg scan_box=720,2212,886,2301 size=700x375
2026-12-01 15:17:52 UTC  CROP  P20 P20_c01.jpg scan_box=1513,610,1673,798 size=596x700 on=page.jpg
2026-12-01 15:17:53 UTC  CROP  P21 P21_c01.jpg scan_box=27,1356,260,1648 size=559x700 on=page.jpg
2026-12-01 15:17:54 UTC  CROP  P21 P21_c02.jpg scan_box=11,1552,228,1855 size=501x700 on=page.jpg
2026-12-01 15:17:55 UTC  CROP  P21 P21_c03.jpg scan_box=3,1807,168,2003 size=589x700 on=page.jpg
2026-12-01 15:18:19 UTC  CROP  P14 P14_c02.jpg scan_box=195,1484,471,1604 size=700x304 on=page.jpg
2026-12-01 15:18:20 UTC  CROP  P21 P21_c04.jpg scan_box=123,1292,483,1636 size=700x669 on=page.jpg
2026-12-01 15:18:21 UTC  CROP  P21 P21_c05.jpg scan_box=111,1607,395,1891 size=700x700 on=page.jpg
2026-12-01 15:18:22 UTC  CROP  P15 P15_c04.jpg scan_box=1086,1553,1316,1682 size=700x393
2026-12-01 15:18:23 UTC  CROP  P05 P05_c04.jpg scan_box=1330,559,1472,609 size=700x246
2026-12-01 15:18:47 UTC  READINGS  places=13 letters=24 seen_sha256=1c7378cef38e29b27c69ee726af5f6b51c0da56a0d6f77d46ae5f524b75ac49d
2026-12-01 15:19:06 UTC  CROP  P14 P14_c03.jpg scan_box=107,1452,363,1600 size=700x405 on=page.jpg
2026-12-01 15:19:08 UTC  CROP  P15 P15_c05.jpg scan_box=546,1652,1102,1940 size=700x363
2026-12-01 15:19:10 UTC  CROP  P21 P21_c06.jpg scan_box=31,1264,427,1668 size=686x700 on=page.jpg
2026-12-01 15:20:24 UTC  APPLY  places=13 changed=4 page_sha256=2ec25d89fb387fea9c5bca3958389457cd7c83e6060492d40af5b3c56344a151 answers_sha256=cf6fb687e944dad0cb8c0f54dcc762a1431d841dc7087867e3c99ac85f47077c unknown_commands=0
2026-12-01 15:20:26 UTC  DONE  all conditions hold
2026-12-01 15:55:12 UTC  DONE  all conditions hold
```
