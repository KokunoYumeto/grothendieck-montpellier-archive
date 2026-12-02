# How the run worked: Q67_09_67_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_09_67_051

Page: cote 67, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:18 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=19
2026-12-02 11:45:19 UTC  CROP  P01 P01_c01.jpg scan_box=137,1354,628,1409 size=700x78 on=G02
2026-12-02 11:45:19 UTC  CROP  P02 P02_c01.jpg scan_box=1970,1607,2424,2081 size=670x700 on=G04
2026-12-02 11:45:20 UTC  CROP  P03 P03_c01.jpg scan_box=1705,2044,2023,2155 size=700x244 on=G04
2026-12-02 11:45:20 UTC  CROP  P04 P04_c01.jpg scan_box=1057,2049,1534,2163 size=700x167 on=G04
2026-12-02 11:45:20 UTC  CROP  P04 P04_c02.jpg scan_box=1029,1872,1529,2001 size=700x181 on=G04
2026-12-02 11:45:20 UTC  CROP  P05 P05_c01.jpg scan_box=273,1917,805,2165 size=700x326 on=G04
2026-12-02 11:45:20 UTC  CROP  P06 P06_c01.jpg scan_box=298,1702,772,1834 size=700x195 on=G03
2026-12-02 11:45:21 UTC  CROP  P07 P07_c01.jpg scan_box=1037,1588,1269,1680 size=700x278 on=G03
2026-12-02 11:45:21 UTC  CROP  P08 P08_c01.jpg scan_box=2444,1493,2776,1687 size=700x409 on=G03
2026-12-02 11:45:21 UTC  CROP  P09 P09_c01.jpg scan_box=2193,1469,2394,1671 size=697x700 on=G02
2026-12-02 11:45:21 UTC  CROP  P10 P10_c01.jpg scan_box=1793,1486,2174,1577 size=700x167 on=G02
2026-12-02 11:45:21 UTC  CROP  P11 P11_c01.jpg scan_box=2357,1318,2660,1488 size=700x393 on=G02
2026-12-02 11:45:22 UTC  CROP  P12 P12_c01.jpg scan_box=2037,1351,2212,1443 size=700x368 on=G02
2026-12-02 11:45:22 UTC  CROP  P13 P13_c01.jpg scan_box=1403,1161,1826,1493 size=700x549 on=G02
2026-12-02 11:45:22 UTC  CROP  P14 P14_c01.jpg scan_box=1024,1117,1243,1372 size=601x700 on=G02
2026-12-02 11:45:23 UTC  CROP  P15 P15_c01.jpg scan_box=1456,959,1918,1136 size=700x268 on=G01
2026-12-02 11:45:23 UTC  CROP  P16 P16_c01.jpg scan_box=1151,1026,1399,1101 size=700x212 on=G01
2026-12-02 11:45:23 UTC  CROP  P17 P17_c01.jpg scan_box=331,785,802,908 size=700x183 on=G01
2026-12-02 11:45:23 UTC  CROP  P17 P17_c02.jpg scan_box=390,1015,963,1121 size=700x129 on=G01
2026-12-02 11:45:23 UTC  CROP  P18 P18_c01.jpg scan_box=392,685,718,768 size=700x178 on=G01
2026-12-02 11:45:24 UTC  CROP  P19 P19_c01.jpg scan_box=1953,98,2457,629 size=664x700 on=page.jpg
2026-12-02 11:45:24 UTC  CROP  P20 P20_c01.jpg scan_box=1576,512,1804,643 size=700x402 on=G01
2026-12-02 11:45:24 UTC  CROP  P22 P22_c01.jpg scan_box=1480,322,1849,509 size=700x355 on=page.jpg
2026-12-02 11:45:24 UTC  CROP  P23 P23_c01.jpg scan_box=2503,462,2847,1024 size=428x700 on=page.jpg
2026-12-02 11:46:38 UTC  CROP  P19 P19_c02.jpg scan_box=2758,675,2857,800 size=554x700 on=page.jpg
2026-12-02 11:46:38 UTC  CROP  P23 P23_c02.jpg scan_box=1953,98,2457,629 size=664x700 on=page.jpg
2026-12-02 11:46:38 UTC  CROP  P15 P15_c02.jpg scan_box=1449,962,1636,1041 size=700x296 on=G01
2026-12-02 11:47:34 UTC  READINGS  places=22 letters=43 seen_sha256=c7d366ab4999d279a58222a6d77e540062c234d89ada1ca8f24c38cb22d694fb
2026-12-02 11:49:18 UTC  CROP  P04 P04_c03.jpg scan_box=1111,1984,1446,2056 size=700x150 on=G04
2026-12-02 11:49:18 UTC  CROP  P06 P06_c02.jpg scan_box=891,1684,1156,1738 size=700x143 on=G03
2026-12-02 11:49:18 UTC  CROP  P12 P12_c02.jpg scan_box=2372,1315,2657,1400 size=700x209 on=G02
2026-12-02 11:49:18 UTC  CROP  P14 P14_c02.jpg scan_box=2654,1002,2873,1153 size=700x483 on=page.jpg
2026-12-02 11:49:18 UTC  CROP  P15 P15_c03.jpg scan_box=2085,836,2437,1118 size=700x561 on=G01
2026-12-02 11:51:03 UTC  CROP  P02 P02_c02.jpg scan_box=2315,1772,2395,1863 size=615x700 on=G04
2026-12-02 11:54:03 UTC  APPLY  places=22 changed=16 page_sha256=8ce00054431965d4bd351fd69baf627e25f5af15b983e72659a6038b486eabdc answers_sha256=0b2398bf1b7d5f3b2bdeddc85e705093fea5ecdcca68d80fb17fac8c7a2a5981 unknown_commands=0
2026-12-02 11:54:03 UTC  DONE  all conditions hold
2026-12-02 12:14:41 UTC  DONE  all conditions hold
```
