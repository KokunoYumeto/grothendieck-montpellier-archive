# How the run worked: Q118_05_118_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_05_118_019

Page: cote 118, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:26 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=30
2026-12-02 12:13:02 UTC  CROP  P01 P01_c01.jpg scan_box=138,48,585,309 size=700x409
2026-12-02 12:13:02 UTC  CROP  P06 P06_c01.jpg scan_box=1343,361,1565,444 size=700x262
2026-12-02 12:13:02 UTC  CROP  P07 P07_c01.jpg scan_box=288,452,506,612 size=700x514
2026-12-02 12:13:02 UTC  CROP  P08 P08_c01.jpg scan_box=742,572,889,660 size=700x419
2026-12-02 12:13:03 UTC  CROP  P09 P09_c01.jpg scan_box=1231,567,1372,644 size=700x382
2026-12-02 12:13:03 UTC  CROP  P10 P10_c01.jpg scan_box=922,657,1136,764 size=700x350
2026-12-02 12:13:03 UTC  CROP  P13 P13_c01.jpg scan_box=300,941,818,1078 size=700x185
2026-12-02 12:13:03 UTC  CROP  P13 P13_c02.jpg scan_box=751,948,1348,1154 size=700x242
2026-12-02 12:13:04 UTC  CROP  P13 P13_c03.jpg scan_box=868,1121,1408,1372 size=700x325
2026-12-02 12:13:04 UTC  CROP  P14 P14_c01.jpg scan_box=180,1130,680,1432 size=700x423
2026-12-02 12:13:04 UTC  CROP  P16 P16_c01.jpg scan_box=1046,1485,1336,1608 size=700x297
2026-12-02 12:13:04 UTC  CROP  P20 P20_c01.jpg scan_box=868,1946,1051,2017 size=700x272
2026-12-02 12:13:05 UTC  CROP  P24 P24_c01.jpg scan_box=574,2133,924,2247 size=700x228
2026-12-02 12:13:05 UTC  CROP  P25 P25_c01.jpg scan_box=1165,2140,1299,2235 size=700x496
2026-12-02 12:13:05 UTC  CROP  P27 P27_c01.jpg scan_box=589,2244,1321,2366 size=700x117
2026-12-02 12:13:05 UTC  CROP  P29 P29_c01.jpg scan_box=1330,2299,1716,2423 size=700x225
2026-12-02 12:13:05 UTC  CROP  P31 P31_c01.jpg scan_box=8,2350,141,2454 size=700x547
2026-12-02 12:14:29 UTC  CROP  P31 P31_c02.jpg scan_box=1293,13,1540,125 size=700x317 on=G01
2026-12-02 12:14:29 UTC  CROP  P18 P18_c01.jpg scan_box=935,1814,1326,1916 size=700x183
2026-12-02 12:14:29 UTC  CROP  P27 P27_c02.jpg scan_box=1027,2232,1315,2362 size=700x316
2026-12-02 12:15:52 UTC  READINGS  places=17 letters=32 seen_sha256=a38c0acee4ea5856fd48baf870ef033ca39e6aa6d672bb09062191f5f4aa44b5
2026-12-02 12:17:44 UTC  CROP  X01 X01_c01.jpg scan_box=1384,2300,1544,2418 size=700x516 on=G05
2026-12-02 12:17:44 UTC  CROP  X02 X02_c01.jpg scan_box=1586,2299,1724,2418 size=700x604 on=G05
2026-12-02 12:19:56 UTC  APPLY  places=17 changed=8 page_sha256=5ce6ff438fc222782cde3474f9e968b9888d292ed2e394daabacab10ee3c6590 answers_sha256=1ece10386ad4961f008cc18b59a535f019e21412ff662abca41180217ba6db23 unknown_commands=0
2026-12-02 12:19:56 UTC  DONE  all conditions hold
2026-12-02 12:57:27 UTC  DONE  all conditions hold
```
