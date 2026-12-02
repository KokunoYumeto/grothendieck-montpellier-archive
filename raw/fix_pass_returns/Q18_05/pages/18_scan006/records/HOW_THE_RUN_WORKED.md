# How the run worked: Q18_05_18_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_05_18_006

Page: cote 18, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 10:00:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:57 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=33
2026-12-02 09:28:44 UTC  CROP  P01 P01_c01.jpg scan_box=547,19,686,172 size=636x700
2026-12-02 09:28:44 UTC  CROP  P01 P01_c02.jpg scan_box=543,176,673,329 size=595x700
2026-12-02 09:28:44 UTC  CROP  P01 P01_c03.jpg scan_box=560,329,748,529 size=658x700
2026-12-02 09:28:44 UTC  CROP  P01 P01_c04.jpg scan_box=565,462,751,642 size=700x677 on=G02
2026-12-02 09:28:44 UTC  CROP  P01 P01_c05.jpg scan_box=425,213,981,350 size=700x172 on=page.jpg
2026-12-02 09:28:44 UTC  CROP  P01 P01_c06.jpg scan_box=791,162,1187,345 size=700x323
2026-12-02 09:28:45 UTC  CROP  P02 P02_c01.jpg scan_box=1355,90,1431,133 size=700x396
2026-12-02 09:28:45 UTC  CROP  P03 P03_c01.jpg scan_box=1468,146,1772,202 size=700x129
2026-12-02 09:28:45 UTC  CROP  P07 P07_c01.jpg scan_box=1635,427,1772,476 size=700x250
2026-12-02 09:28:45 UTC  CROP  P08 P08_c01.jpg scan_box=1421,488,1468,541 size=621x700
2026-12-02 09:28:45 UTC  CROP  P10 P10_c01.jpg scan_box=1740,491,1779,531 size=682x700
2026-12-02 09:28:45 UTC  CROP  P11 P11_c01.jpg scan_box=1959,476,2001,518 size=700x700
2026-12-02 09:28:46 UTC  CROP  P13 P13_c01.jpg scan_box=1527,648,1614,717 size=700x555
2026-12-02 09:28:46 UTC  CROP  P13 P13_c02.jpg scan_box=1693,647,1973,723 size=700x190
2026-12-02 09:28:46 UTC  CROP  P15 P15_c01.jpg scan_box=1798,827,1944,879 size=700x249
2026-12-02 09:28:46 UTC  CROP  P16 P16_c01.jpg scan_box=1626,889,1900,943 size=700x138
2026-12-02 09:28:46 UTC  CROP  P18 P18_c01.jpg scan_box=1542,952,1588,999 size=685x700
2026-12-02 09:28:46 UTC  CROP  P19 P19_c01.jpg scan_box=1751,952,1793,999 size=626x700
2026-12-02 09:28:47 UTC  CROP  P20 P20_c01.jpg scan_box=1812,954,1917,1002 size=700x320
2026-12-02 09:28:47 UTC  CROP  P24 P24_c01.jpg scan_box=578,1219,846,1372 size=700x400
2026-12-02 09:28:47 UTC  CROP  P24 P24_c02.jpg scan_box=892,1210,1309,1393 size=700x307
2026-12-02 09:28:47 UTC  CROP  P25 P25_c01.jpg scan_box=231,1384,286,1463 size=487x700
2026-12-02 09:28:47 UTC  CROP  P26 P26_c01.jpg scan_box=1267,1384,1396,1459 size=700x407
2026-12-02 09:28:47 UTC  CROP  P27 P27_c01.jpg scan_box=1489,1367,1624,1464 size=700x503
2026-12-02 09:28:48 UTC  CROP  P28 P28_c01.jpg scan_box=244,1475,320,1543 size=700x626
2026-12-02 09:28:48 UTC  CROP  P33 P33_c01.jpg scan_box=1208,1507,1402,1586 size=700x285
2026-12-02 09:28:48 UTC  CROP  P33 P33_c02.jpg scan_box=1407,1495,1489,1594 size=580x700
2026-12-02 09:30:14 UTC  READINGS  places=22 letters=44 seen_sha256=c6d3e4b1f6f1fe114965e3744f33b8ca6621d6a0fedd0936b9a607d06759e145
2026-12-02 09:32:00 UTC  CROP-REFUSED  P03 used=27 cap=27
2026-12-02 09:32:00 UTC  CROP-REFUSED  P33 used=27 cap=27
2026-12-02 09:34:09 UTC  APPLY  places=22 changed=6 page_sha256=b07f76b06d64aa17f2efd5e21fcd1d1dcb3e0d19b6076ea600d588aaed4c9a0e answers_sha256=aa6e6f62b16d72a284811e5dbb6322078731c4499f999884650e8759d84b9cf1 unknown_commands=0
2026-12-02 09:34:09 UTC  DONE  all conditions hold
2026-12-02 09:59:26 UTC  APPLY  places=22 changed=6 page_sha256=b07f76b06d64aa17f2efd5e21fcd1d1dcb3e0d19b6076ea600d588aaed4c9a0e answers_sha256=8274f616434da68899c0fe557b2733f9940ba72c0f78d7784bb2a219e2138722 unknown_commands=0
2026-12-02 09:59:26 UTC  DONE  all conditions hold
2026-12-02 10:00:33 UTC  DONE  all conditions hold
```
