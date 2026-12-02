# How the run worked: Q91_12_91_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_12_91_079

Page: cote 91, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 13:13:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:26 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=27
2026-12-02 12:38:32 UTC  CROP  P03 P03_c01.jpg scan_box=1508,113,1665,186 size=700x325
2026-12-02 12:38:33 UTC  CROP  P05 P05_c01.jpg scan_box=297,224,411,337 size=700x694
2026-12-02 12:38:33 UTC  CROP  P06 P06_c01.jpg scan_box=728,337,852,439 size=700x576
2026-12-02 12:38:33 UTC  CROP  P07 P07_c01.jpg scan_box=849,336,1128,436 size=700x251
2026-12-02 12:38:34 UTC  CROP  P08 P08_c01.jpg scan_box=313,482,581,608 size=700x329
2026-12-02 12:38:34 UTC  CROP  P09 P09_c01.jpg scan_box=468,853,569,932 size=700x548
2026-12-02 12:38:34 UTC  CROP  P14 P14_c01.jpg scan_box=1260,1182,1445,1291 size=700x412
2026-12-02 12:38:34 UTC  CROP  P14 P14_c02.jpg scan_box=1458,1205,1667,1331 size=700x422
2026-12-02 12:38:35 UTC  CROP  P16 P16_c01.jpg scan_box=817,1352,921,1470 size=617x700
2026-12-02 12:38:35 UTC  CROP  P17 P17_c01.jpg scan_box=675,1571,770,1641 size=700x516
2026-12-02 12:38:35 UTC  CROP  P18 P18_c01.jpg scan_box=718,1634,859,1685 size=700x253
2026-12-02 12:38:35 UTC  CROP  P19 P19_c01.jpg scan_box=1380,1589,1478,1654 size=700x464
2026-12-02 12:38:36 UTC  CROP  P20 P20_c01.jpg scan_box=290,1684,818,1770 size=700x114
2026-12-02 12:38:36 UTC  CROP  P22 P22_c01.jpg scan_box=704,1753,933,1808 size=700x168
2026-12-02 12:38:36 UTC  CROP  P24 P24_c01.jpg scan_box=1480,1944,1588,2018 size=700x480
2026-12-02 12:38:36 UTC  CROP  P25 P25_c01.jpg scan_box=881,1991,1156,2066 size=700x191
2026-12-02 12:38:37 UTC  CROP  P27 P27_c01.jpg scan_box=767,2114,1076,2192 size=700x177
2026-12-02 12:38:37 UTC  CROP  P28 P28_c01.jpg scan_box=37,1432,507,1716 size=700x423
2026-12-02 12:38:37 UTC  CROP  P28 P28_c02.jpg scan_box=34,1682,397,2092 size=620x700
2026-12-02 12:40:18 UTC  CROP  P17 P17_c02.jpg scan_box=332,1619,521,1717 size=700x363
2026-12-02 12:40:19 UTC  CROP  P18 P18_c02.jpg scan_box=863,1621,1000,1692 size=700x363
2026-12-02 12:40:20 UTC  CROP  P23 P23_c01.jpg scan_box=1117,1942,1244,2015 size=700x402
2026-12-02 12:40:22 UTC  CROP  P11 P11_c01.jpg scan_box=1252,860,1632,948 size=700x162
2026-12-02 12:40:24 UTC  READINGS  places=21 letters=41 seen_sha256=e38fe41b81310936d57c8ebcb2daecae62bc829b58ff33d972da7a909a16c56b
2026-12-02 12:43:07 UTC  CROP  X01 X01_c01.jpg scan_box=728,337,852,439 size=700x576 on=G01
2026-12-02 12:48:26 UTC  APPLY  places=21 changed=12 page_sha256=a07bbcf7f74c4488047c66f5046d532f4d42826d6bbbf5f337c30f50e147c64b answers_sha256=9c7d92a400ef32b433b1bf1a2c955e8c9c504951d1ba30d26c03d57e80ecfa43 unknown_commands=0
2026-12-02 12:48:26 UTC  DONE  all conditions hold
2026-12-02 13:09:58 UTC  APPLY  places=21 changed=12 page_sha256=a07bbcf7f74c4488047c66f5046d532f4d42826d6bbbf5f337c30f50e147c64b answers_sha256=8480e4967d0dbcfea01b5405dc8382479fa62f3d534e383aa5d053038f603fba unknown_commands=0
2026-12-02 13:09:58 UTC  DONE  all conditions hold
2026-12-02 13:13:05 UTC  DONE  all conditions hold
```
