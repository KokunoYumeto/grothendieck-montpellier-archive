# How the run worked: Q43_01_43_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_01_43_004

Page: cote 43, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 18 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 9 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P43 (none (G05 x0.85)).

## The log

```
2026-12-02 08:16:59 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=69
2026-12-02 08:19:13 UTC  CROP  P01 P01_c01.jpg scan_box=451,70,528,117 size=700x427
2026-12-02 08:19:14 UTC  CROP  P02 P02_c01.jpg scan_box=447,183,517,229 size=700x460
2026-12-02 08:19:14 UTC  CROP  P03 P03_c01.jpg scan_box=745,164,833,251 size=700x692
2026-12-02 08:19:15 UTC  CROP  P04 P04_c01.jpg scan_box=848,182,1053,239 size=700x195
2026-12-02 08:19:15 UTC  CROP  P06 P06_c01.jpg scan_box=1285,182,1476,236 size=700x198
2026-12-02 08:19:16 UTC  CROP  P07 P07_c01.jpg scan_box=928,260,1065,310 size=700x255
2026-12-02 08:19:16 UTC  CROP  P08 P08_c01.jpg scan_box=369,323,452,407 size=692x700
2026-12-02 08:19:16 UTC  CROP  P11 P11_c01.jpg scan_box=1465,403,1525,452 size=700x572
2026-12-02 08:19:17 UTC  CROP  P16 P16_c01.jpg scan_box=1424,510,1662,595 size=700x250
2026-12-02 08:19:17 UTC  CROP  P17 P17_c01.jpg scan_box=1692,527,1825,602 size=700x395
2026-12-02 08:19:18 UTC  CROP  P20 P20_c01.jpg scan_box=392,696,720,767 size=700x152
2026-12-02 08:19:18 UTC  CROP  P22 P22_c01.jpg scan_box=1539,700,1601,750 size=700x565
2026-12-02 08:19:19 UTC  CROP  P26 P26_c01.jpg scan_box=836,834,952,939 size=700x634
2026-12-02 08:19:19 UTC  CROP  P27 P27_c01.jpg scan_box=1476,843,1596,929 size=700x502
2026-12-02 08:19:20 UTC  CROP  P31 P31_c01.jpg scan_box=709,1179,941,1278 size=700x299
2026-12-02 08:19:20 UTC  CROP  P34 P34_c01.jpg scan_box=680,1394,868,1502 size=700x402
2026-12-02 08:19:20 UTC  CROP  P34 P34_c02.jpg scan_box=1106,1393,1268,1485 size=700x398
2026-12-02 08:19:21 UTC  CROP  P38 P38_c01.jpg scan_box=1134,1530,1237,1588 size=700x394
2026-12-02 08:19:21 UTC  CROP  P39 P39_c01.jpg scan_box=1462,1535,1583,1593 size=700x336
2026-12-02 08:19:22 UTC  CROP  P40 P40_c01.jpg scan_box=467,1626,624,1673 size=700x210
2026-12-02 08:19:22 UTC  CROP  P46 P46_c01.jpg scan_box=1372,1703,1445,1753 size=700x479
2026-12-02 08:19:23 UTC  CROP  P47 P47_c01.jpg scan_box=1353,1739,1490,1814 size=700x383
2026-12-02 08:19:23 UTC  CROP  P49 P49_c01.jpg scan_box=417,1873,512,1929 size=700x413
2026-12-02 08:19:24 UTC  CROP  P51 P51_c01.jpg scan_box=1100,1835,1376,1922 size=700x221
2026-12-02 08:19:24 UTC  CROP  P52 P52_c01.jpg scan_box=1386,1832,1476,1924 size=685x700
2026-12-02 08:19:24 UTC  CROP  P57 P57_c01.jpg scan_box=973,2110,1087,2209 size=700x608
2026-12-02 08:19:25 UTC  CROP  P57 P57_c02.jpg scan_box=1481,2107,1712,2209 size=700x309
2026-12-02 08:19:25 UTC  CROP  P58 P58_c01.jpg scan_box=934,2234,1042,2296 size=700x402
2026-12-02 08:19:26 UTC  CROP  P59 P59_c01.jpg scan_box=1048,2232,1141,2293 size=700x459
2026-12-02 08:19:26 UTC  CROP  P62 P62_c01.jpg scan_box=598,2333,696,2433 size=686x700
2026-12-02 08:19:26 UTC  CROP  P63 P63_c01.jpg scan_box=1120,2323,1263,2401 size=700x382
2026-12-02 08:19:27 UTC  CROP  P66 P66_c01.jpg scan_box=1229,2423,1329,2495 size=700x504
2026-12-02 08:19:27 UTC  CROP  P67 P67_c01.jpg scan_box=1626,2416,1818,2497 size=700x295
2026-12-02 08:19:28 UTC  CROP  P68 P68_c01.jpg scan_box=568,2496,857,2582 size=700x208
2026-12-02 08:20:38 UTC  CROP  P66 P66_c02.jpg scan_box=1016,2432,1119,2499 size=700x455
2026-12-02 08:20:39 UTC  CROP  P63 P63_c02.jpg scan_box=1376,2337,1439,2396 size=700x656
2026-12-02 08:22:13 UTC  READINGS  places=34 letters=58 seen_sha256=a510ecb10c200d4d8723604bbc371ce7ea01ba1e5873fc13deffcb2b46f34ec4
2026-12-02 08:23:10 UTC  CROP  P57 P57_c03.jpg scan_box=1228,2126,1348,2221 size=700x554
2026-12-02 08:23:10 UTC  CROP  P33 P33_c01.jpg scan_box=877,1286,933,1332 size=700x575
2026-12-02 08:25:57 UTC  APPLY  places=34 changed=21 page_sha256=3e9bce95d99ed46401ad121cc528bf4111b8c251c574b7b88c462582871fb364 answers_sha256=0efe273dd4cdb21ccd7816385ae3220f076ae0078e3d7d1b6e9edeb80d9e6211 unknown_commands=0
2026-12-02 08:25:57 UTC  DONE  all conditions hold
2026-12-02 08:59:39 UTC  APPLY  places=34 changed=21 page_sha256=3e9bce95d99ed46401ad121cc528bf4111b8c251c574b7b88c462582871fb364 answers_sha256=ab7153f9dacd580c3e5e6ca7e3254c7ff384d832263c067d2c32938c7bdff381 unknown_commands=0
2026-12-02 08:59:39 UTC  DONE  all conditions hold
2026-12-02 09:01:28 UTC  DONE  all conditions hold
```
