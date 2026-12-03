# How the run worked: Q157x1_04_157-1_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_04_157-1_018

Page: cote 157-1, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 18:21:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:16 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-03 18:14:26 UTC  CROP  P01 P01_c01.jpg scan_box=521,234,839,314 size=700x176
2026-12-03 18:14:26 UTC  CROP  P04 P04_c01.jpg scan_box=1157,315,1290,373 size=700x305
2026-12-03 18:14:26 UTC  CROP  P05 P05_c01.jpg scan_box=508,404,717,482 size=700x261
2026-12-03 18:14:26 UTC  CROP  P06 P06_c01.jpg scan_box=1080,438,1203,509 size=700x404
2026-12-03 18:14:26 UTC  CROP  P07 P07_c01.jpg scan_box=704,538,813,596 size=700x372
2026-12-03 18:14:26 UTC  CROP  P09 P09_c01.jpg scan_box=650,761,1081,870 size=700x177
2026-12-03 18:14:27 UTC  CROP  P11 P11_c01.jpg scan_box=879,1166,1062,1241 size=700x287
2026-12-03 18:14:27 UTC  CROP  P12 P12_c01.jpg scan_box=570,1304,747,1391 size=700x344
2026-12-03 18:14:27 UTC  CROP  P12 P12_c02.jpg scan_box=572,1457,772,1561 size=700x364
2026-12-03 18:14:27 UTC  CROP  P14 P14_c01.jpg scan_box=884,1632,1130,1699 size=700x191
2026-12-03 18:14:27 UTC  CROP  P15 P15_c01.jpg scan_box=796,1690,971,1810 size=700x480
2026-12-03 18:14:27 UTC  CROP  P16 P16_c01.jpg scan_box=251,1835,535,1918 size=700x205
2026-12-03 18:14:28 UTC  CROP  P19 P19_c01.jpg scan_box=674,2148,952,2236 size=700x222
2026-12-03 18:14:28 UTC  CROP  P20 P20_c01.jpg scan_box=1134,2108,1219,2182 size=700x609
2026-12-03 18:14:28 UTC  CROP  P21 P21_c01.jpg scan_box=1261,2132,1404,2209 size=700x377
2026-12-03 18:14:28 UTC  CROP  P22 P22_c01.jpg scan_box=241,2225,557,2306 size=700x179
2026-12-03 18:14:28 UTC  CROP  P24 P24_c01.jpg scan_box=35,1918,198,1988 size=700x301 on=G04
2026-12-03 18:14:28 UTC  CROP  P25 P25_c01.jpg scan_box=24,1924,420,2330 size=683x700 on=G04
2026-12-03 18:14:28 UTC  CROP  P25 P25_c02.jpg scan_box=339,1723,784,2111 size=700x610 on=G04
2026-12-03 18:16:40 UTC  READINGS  places=17 letters=17 seen_sha256=9fab4883e45d1fbedaf1e175b62a6e84b977bed96324c74fae84b4fe95848fb0
2026-12-03 18:18:29 UTC  CROP  P24 P24_c02.jpg scan_box=87,67,188,156 size=700x617 on=page.jpg
2026-12-03 18:18:29 UTC  CROP  P15 P15_c02.jpg scan_box=614,1747,795,1819 size=700x278 on=G04
2026-12-03 18:20:25 UTC  CROP  P03 P03_c01.jpg scan_box=599,300,1121,381 size=700x109 on=G01
2026-12-03 18:21:44 UTC  APPLY  places=17 changed=12 page_sha256=00207a08c59c43340818c7824fa7dadb2129a2bf46fef99cf8d65d7783c1e4d8 answers_sha256=a5babf1fa987fb5c3d9bdd0a46bf7adf9bb2a7e644441a345ec30c50e683fb90 unknown_commands=0
2026-12-03 18:21:44 UTC  DONE  all conditions hold
```
