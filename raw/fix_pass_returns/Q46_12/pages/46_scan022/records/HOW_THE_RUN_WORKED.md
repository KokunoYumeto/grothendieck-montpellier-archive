# How the run worked: Q46_12_46_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_12_46_022

Page: cote 46, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:04:09 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-03 17:05:31 UTC  CROP  P02 P02_c01.jpg scan_box=820,251,1175,343 size=700x181
2026-12-03 17:05:32 UTC  CROP  P04 P04_c01.jpg scan_box=850,446,1241,565 size=700x213
2026-12-03 17:05:32 UTC  CROP  P05 P05_c01.jpg scan_box=419,704,571,786 size=700x378
2026-12-03 17:05:32 UTC  CROP  P06 P06_c01.jpg scan_box=616,684,839,769 size=700x267
2026-12-03 17:05:33 UTC  CROP  P08 P08_c01.jpg scan_box=790,1351,1303,1499 size=700x202
2026-12-03 17:05:33 UTC  CROP  P09 P09_c01.jpg scan_box=271,1500,657,1582 size=700x149
2026-12-03 17:05:33 UTC  CROP  P12 P12_c01.jpg scan_box=1064,1574,1160,1666 size=700x671
2026-12-03 17:05:34 UTC  CROP  P13 P13_c01.jpg scan_box=305,1661,860,1738 size=700x97
2026-12-03 17:05:34 UTC  CROP  P14 P14_c01.jpg scan_box=1008,1736,1237,1816 size=700x245
2026-12-03 17:05:35 UTC  CROP  P15 P15_c01.jpg scan_box=441,1816,576,1890 size=700x384
2026-12-03 17:05:35 UTC  CROP  P16 P16_c01.jpg scan_box=971,1816,1168,1888 size=700x256
2026-12-03 17:05:35 UTC  CROP  P18 P18_c01.jpg scan_box=296,1976,573,2043 size=700x169
2026-12-03 17:05:36 UTC  CROP  P19 P19_c01.jpg scan_box=983,2001,1217,2086 size=700x254
2026-12-03 17:05:36 UTC  CROP  P20 P20_c01.jpg scan_box=703,2062,1111,2143 size=700x139
2026-12-03 17:06:25 UTC  CROP  P21 P21_c01.jpg scan_box=22,1506,266,2102 size=287x700
2026-12-03 17:06:25 UTC  CROP  P22 P22_c01.jpg scan_box=22,933,266,1537 size=283x700
2026-12-03 17:06:26 UTC  CROP  P23 P23_c01.jpg scan_box=26,599,266,971 size=452x700
2026-12-03 17:06:26 UTC  CROP  P24 P24_c01.jpg scan_box=178,891,266,1514 size=99x700
2026-12-03 17:07:26 UTC  READINGS  places=19 letters=37 seen_sha256=06554376eff00fe92c2c20016f2e05242ac66e10b3029314eae5f04b965f2b5f
2026-12-03 17:08:45 UTC  CROP  P04 P04_c02.jpg scan_box=552,465,722,569 size=700x428
2026-12-03 17:08:45 UTC  CROP  P08 P08_c02.jpg scan_box=1171,1378,1260,1489 size=561x700
2026-12-03 17:08:45 UTC  CROP  P21 P21_c02.jpg scan_box=1307,2007,1653,2137 size=700x263 on=G05
2026-12-03 17:08:46 UTC  CROP  P23 P23_c02.jpg scan_box=117,861,209,1153 size=221x700 on=page.jpg
2026-12-03 17:08:46 UTC  CROP  X01 X01_c01.jpg scan_box=1236,1890,1504,1973 size=700x217 on=G05
2026-12-03 17:12:21 UTC  APPLY  places=19 changed=9 page_sha256=3315be8cef8c1ee5721bdc6e1e3c824daa8c47b04b6687ed22b142bcb0f76e6d answers_sha256=28f47e11235273bc98ec38a0a7e30b400917090512dd7c21da67417df2acba5c unknown_commands=0
2026-12-03 17:12:21 UTC  DONE  all conditions hold
2026-12-03 17:18:05 UTC  DONE  all conditions hold
```
