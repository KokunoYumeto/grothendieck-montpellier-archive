# How the run worked: Q101_07_101_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_07_101_039

Page: cote 101, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:56 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=24
2026-12-02 09:21:04 UTC  CROP  P02 P02_c01.jpg scan_box=348,164,565,228 size=700x206
2026-12-02 09:21:04 UTC  CROP  P03 P03_c01.jpg scan_box=700,257,858,313 size=700x248
2026-12-02 09:21:04 UTC  CROP  P06 P06_c01.jpg scan_box=867,441,952,503 size=700x511
2026-12-02 09:21:04 UTC  CROP  P08 P08_c01.jpg scan_box=967,681,1142,750 size=700x276
2026-12-02 09:21:04 UTC  CROP  P12 P12_c01.jpg scan_box=1533,1039,1641,1113 size=700x480
2026-12-02 09:21:04 UTC  CROP  P14 P14_c01.jpg scan_box=1015,1124,1592,1224 size=700x121
2026-12-02 09:21:05 UTC  CROP  P15 P15_c01.jpg scan_box=1017,1382,1142,1440 size=700x325
2026-12-02 09:21:05 UTC  CROP  P16 P16_c01.jpg scan_box=444,1471,747,1542 size=700x164
2026-12-02 09:21:05 UTC  CROP  P17 P17_c01.jpg scan_box=1613,1654,1699,1715 size=700x497
2026-12-02 09:21:05 UTC  CROP  P18 P18_c01.jpg scan_box=765,1744,1074,1814 size=700x159
2026-12-02 09:21:05 UTC  CROP  P19 P19_c01.jpg scan_box=556,1823,782,1937 size=700x353
2026-12-02 09:21:05 UTC  CROP  P19 P19_c02.jpg scan_box=1034,1808,1420,1921 size=700x205
2026-12-02 09:21:05 UTC  CROP  P20 P20_c01.jpg scan_box=381,1948,501,2017 size=700x402
2026-12-02 09:21:06 UTC  CROP  P23 P23_c01.jpg scan_box=773,2049,963,2150 size=700x372 on=G07
2026-12-02 09:21:06 UTC  CROP  P23 P23_c02.jpg scan_box=1137,2048,1343,2160 size=700x381 on=G07
2026-12-02 09:21:06 UTC  CROP  P24 P24_c01.jpg scan_box=1540,2145,1647,2199 size=700x353
2026-12-02 09:21:06 UTC  CROP  X01 X01_c01.jpg scan_box=333,1492,430,1550 size=700x419 on=G05
2026-12-02 09:22:20 UTC  READINGS  places=14 letters=26 seen_sha256=10aaade57ea212f7039f54d6fb5a798c2543b473487b9689d54843e2b7501743
2026-12-02 09:23:26 UTC  CROP  P19 P19_c03.jpg scan_box=629,1832,782,2035 size=528x700
2026-12-02 09:24:25 UTC  APPLY  places=14 changed=5 page_sha256=3d9b21a67b816e4dfef6ffd29714bdf2b700e0e46ec5c979912fc64d65e70a50 answers_sha256=1dd2288e36963adffa93b53b9ba153e63b88049640d255d51d91fc6a756e11ab unknown_commands=0
2026-12-02 09:24:25 UTC  DONE  all conditions hold
2026-12-02 09:54:50 UTC  DONE  all conditions hold
```
