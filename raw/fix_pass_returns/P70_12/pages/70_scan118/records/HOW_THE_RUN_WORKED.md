# How the run worked: P70_12_70_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_12_70_118

Page: cote 70, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:55 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=20
2026-12-01 18:44:20 UTC  CROP  P01 P01_c01.jpg scan_box=557,83,649,147 size=700x487
2026-12-01 18:44:21 UTC  CROP  P03 P03_c01.jpg scan_box=1062,362,1175,460 size=700x607
2026-12-01 18:44:22 UTC  CROP  P04 P04_c01.jpg scan_box=449,419,1025,549 size=700x158
2026-12-01 18:44:23 UTC  CROP  P05 P05_c01.jpg scan_box=338,571,543,684 size=700x386
2026-12-01 18:44:23 UTC  CROP  P06 P06_c01.jpg scan_box=551,541,1117,633 size=700x114
2026-12-01 18:44:24 UTC  CROP  P06 P06_c02.jpg scan_box=1065,523,1631,616 size=700x115
2026-12-01 18:44:25 UTC  CROP  P07 P07_c01.jpg scan_box=738,722,1500,822 size=700x92
2026-12-01 18:44:26 UTC  CROP  P08 P08_c01.jpg scan_box=350,870,478,973 size=700x563
2026-12-01 18:44:26 UTC  CROP  P09 P09_c01.jpg scan_box=1310,797,1633,924 size=700x275
2026-12-01 18:44:26 UTC  CROP  P10 P10_c01.jpg scan_box=788,1056,970,1144 size=700x338
2026-12-01 18:44:27 UTC  CROP  P11 P11_c01.jpg scan_box=550,1160,668,1280 size=688x700
2026-12-01 18:44:27 UTC  CROP  P12 P12_c01.jpg scan_box=815,1173,944,1286 size=700x613
2026-12-01 18:44:27 UTC  CROP  P13 P13_c01.jpg scan_box=1295,1159,1666,1269 size=700x208
2026-12-01 18:44:28 UTC  CROP  P14 P14_c01.jpg scan_box=637,1529,899,1685 size=700x417
2026-12-01 18:44:28 UTC  CROP  P15 P15_c01.jpg scan_box=479,1721,799,1834 size=700x247
2026-12-01 18:44:29 UTC  CROP  P16 P16_c01.jpg scan_box=1013,1734,1237,1829 size=700x297
2026-12-01 18:44:29 UTC  CROP  P17 P17_c01.jpg scan_box=561,1859,995,1959 size=700x161
2026-12-01 18:44:29 UTC  CROP  P18 P18_c01.jpg scan_box=1152,2141,1449,2219 size=700x184
2026-12-01 18:44:29 UTC  CROP  P19 P19_c01.jpg scan_box=355,2244,543,2328 size=700x313
2026-12-01 18:44:30 UTC  CROP  P20 P20_c01.jpg scan_box=573,2275,1086,2357 size=700x112
2026-12-01 18:44:30 UTC  CROP  P20 P20_c02.jpg scan_box=1075,2260,1604,2351 size=700x120
2026-12-01 18:44:30 UTC  CROP  P21 P21_c01.jpg scan_box=35,519,285,701 size=700x510
2026-12-01 18:44:30 UTC  CROP  P21 P21_c02.jpg scan_box=15,675,296,883 size=700x518
2026-12-02 07:57:24 UTC  CROP  P21 P21_c03.jpg scan_box=29,413,429,685 size=700x476 on=G02
2026-12-02 07:57:24 UTC  CROP  P17 P17_c02.jpg scan_box=834,1858,1002,1947 size=700x371
2026-12-02 07:59:28 UTC  READINGS  places=20 letters=40 seen_sha256=ee37ca702e0241ab6832cd3db0cd29404c83ba7100538903577d62c9b4f5c771
2026-12-02 08:02:00 UTC  CROP  P10 P10_c02.jpg scan_box=854,1070,935,1137 size=700x579
2026-12-02 08:02:01 UTC  CROP  P20 P20_c03.jpg scan_box=927,2256,1064,2354 size=700x501
2026-12-02 08:04:39 UTC  APPLY  places=20 changed=7 page_sha256=ce698be6d83d59bd8adebe09893d664e8d113d02b2c6a659396a0cd2c205c342 answers_sha256=b00159ba51c703e11e69a830a568fd2d6b364d13f3b6cb028bf0eeab9855db01 unknown_commands=0
2026-12-02 08:04:39 UTC  DONE  all conditions hold
2026-12-02 08:29:30 UTC  DONE  all conditions hold
2026-12-02 08:31:40 UTC  APPLY  places=20 changed=7 page_sha256=ce698be6d83d59bd8adebe09893d664e8d113d02b2c6a659396a0cd2c205c342 answers_sha256=b00159ba51c703e11e69a830a568fd2d6b364d13f3b6cb028bf0eeab9855db01 unknown_commands=0
2026-12-02 08:31:41 UTC  DONE  all conditions hold
2026-12-02 08:32:29 UTC  DONE  all conditions hold
```
