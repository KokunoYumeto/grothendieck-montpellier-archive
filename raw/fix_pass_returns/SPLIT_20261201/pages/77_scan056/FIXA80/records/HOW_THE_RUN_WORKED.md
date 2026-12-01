# How the run worked: FIXA80_77_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA80_77_056

Page: cote 77, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:06:41 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=0
2026-12-01 11:07:27 UTC  CROP  P02 P02_c01.jpg scan_box=634,183,715,274 size=623x700
2026-12-01 11:07:27 UTC  CROP  P04 P04_c01.jpg scan_box=278,242,654,338 size=700x179
2026-12-01 11:07:27 UTC  CROP  P04 P04_c02.jpg scan_box=1458,176,1621,266 size=700x387
2026-12-01 11:07:27 UTC  CROP  P05 P05_c01.jpg scan_box=349,290,632,428 size=700x341
2026-12-01 11:07:27 UTC  CROP  P06 P06_c01.jpg scan_box=901,277,1209,395 size=700x268
2026-12-01 11:07:27 UTC  CROP  P09 P09_c01.jpg scan_box=732,512,817,621 size=546x700
2026-12-01 11:07:27 UTC  CROP  P11 P11_c01.jpg scan_box=1401,486,1489,572 size=700x684
2026-12-01 11:07:27 UTC  CROP  P12 P12_c01.jpg scan_box=416,606,628,722 size=700x383
2026-12-01 11:07:27 UTC  CROP  P13 P13_c01.jpg scan_box=701,614,967,699 size=700x224
2026-12-01 11:07:27 UTC  CROP  P14 P14_c01.jpg scan_box=1362,574,1473,671 size=700x612
2026-12-01 11:07:27 UTC  CROP  P15 P15_c01.jpg scan_box=414,700,831,816 size=700x195
2026-12-01 11:07:27 UTC  CROP  P16 P16_c01.jpg scan_box=880,760,1332,852 size=700x142
2026-12-01 11:07:27 UTC  CROP  P17 P17_c01.jpg scan_box=741,952,881,1102 size=653x700
2026-12-01 11:07:27 UTC  CROP  P19 P19_c01.jpg scan_box=1086,1071,1190,1144 size=700x491
2026-12-01 11:07:27 UTC  CROP  P20 P20_c01.jpg scan_box=587,1287,817,1399 size=700x341
2026-12-01 11:07:27 UTC  CROP  P20 P20_c02.jpg scan_box=1290,1266,1393,1348 size=700x557
2026-12-01 11:07:28 UTC  CROP  P22 P22_c01.jpg scan_box=236,1916,328,2013 size=664x700
2026-12-01 11:07:28 UTC  CROP  P23 P23_c01.jpg scan_box=483,1891,629,1975 size=700x403
2026-12-01 11:07:28 UTC  CROP  P24 P24_c01.jpg scan_box=1286,1912,1429,2009 size=700x475
2026-12-01 11:07:28 UTC  CROP  P25 P25_c01.jpg scan_box=244,2083,1393,2323 size=700x146 on=page.jpg
2026-12-01 11:07:28 UTC  CROP  P25 P25_c02.jpg scan_box=912,2063,1637,2259 size=700x189 on=page.jpg
2026-12-01 11:07:28 UTC  CROP  P26 P26_c01.jpg scan_box=16,1003,232,1259 size=591x700 on=page.jpg
2026-12-01 11:08:29 UTC  READINGS  places=26 letters=47 seen_sha256=ab4f65d5261ff6879ab0fd9c1b406bd2d1c93f6252c38aeb025c31149feba8c0
2026-12-01 11:08:55 UTC  CROP  P17 P17_c02.jpg scan_box=554,946,673,1063 size=700x688
2026-12-01 11:08:55 UTC  CROP  P25 P25_c03.jpg scan_box=492,2155,897,2291 size=700x235 on=page.jpg
2026-12-01 11:08:56 UTC  CROP  P04 P04_c03.jpg scan_box=1457,168,1652,285 size=700x420 on=G02
2026-12-01 11:08:56 UTC  CROP  P26 P26_c02.jpg scan_box=40,1003,216,1160 size=700x624 on=page.jpg
2026-12-01 15:06:50 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=24
2026-12-01 15:07:13 UTC  READINGS  places=24 letters=43 seen_sha256=bf8321f75f16c60923455d44278d04a506533faefe43ae8c85b910e02c41c39c
2026-12-01 15:08:23 UTC  APPLY  places=24 changed=5 page_sha256=5ea30861623f12af7ce14d35b186907aa7d0cb8bfa6515c611f1b8606f2bee76 answers_sha256=d3f429d276b2252a1823e0b933a272777e3505347081acafd80a7363f1ded452 unknown_commands=0
2026-12-01 15:08:24 UTC  DONE  all conditions hold
2026-12-01 15:32:54 UTC  DONE  all conditions hold
2026-12-01 15:35:25 UTC  DONE  all conditions hold
```
