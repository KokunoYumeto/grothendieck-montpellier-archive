# How the run worked: Q156x8_06_156-8_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_06_156-8_031

Page: cote 156-8, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 08:58:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 30 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:51:47 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=39
2026-12-03 08:52:17 UTC  CROP  P01 P01_c01.jpg scan_box=1093,20,1564,164 size=700x214
2026-12-03 08:52:17 UTC  CROP  P02 P02_c01.jpg scan_box=961,137,1065,213 size=700x512
2026-12-03 08:52:17 UTC  CROP  P03 P03_c01.jpg scan_box=869,213,1056,298 size=700x318
2026-12-03 08:52:17 UTC  CROP  P06 P06_c01.jpg scan_box=1196,385,1389,456 size=700x258
2026-12-03 08:52:17 UTC  CROP  P08 P08_c01.jpg scan_box=1408,411,1652,526 size=700x330
2026-12-03 08:52:18 UTC  CROP  P09 P09_c01.jpg scan_box=274,723,474,840 size=700x410
2026-12-03 08:52:18 UTC  CROP  P10 P10_c01.jpg scan_box=470,612,1062,741 size=700x153
2026-12-03 08:52:18 UTC  CROP  P11 P11_c01.jpg scan_box=546,719,744,797 size=700x276
2026-12-03 08:52:18 UTC  CROP  P12 P12_c01.jpg scan_box=787,700,975,789 size=700x331
2026-12-03 08:52:18 UTC  CROP  P13 P13_c01.jpg scan_box=299,828,468,926 size=700x406
2026-12-03 08:52:18 UTC  CROP  P14 P14_c01.jpg scan_box=1300,754,1666,855 size=700x193
2026-12-03 08:52:19 UTC  CROP  P15 P15_c01.jpg scan_box=997,892,1232,983 size=700x271
2026-12-03 08:52:19 UTC  CROP  P16 P16_c01.jpg scan_box=538,991,833,1090 size=700x235
2026-12-03 08:52:19 UTC  CROP  P18 P18_c01.jpg scan_box=541,1057,774,1145 size=700x264
2026-12-03 08:52:19 UTC  CROP  P20 P20_c01.jpg scan_box=1409,991,1625,1084 size=700x301
2026-12-03 08:52:19 UTC  CROP  P21 P21_c01.jpg scan_box=945,1108,1029,1186 size=700x650
2026-12-03 08:52:19 UTC  CROP  P22 P22_c01.jpg scan_box=1111,1113,1200,1197 size=700x661
2026-12-03 08:52:19 UTC  CROP  P23 P23_c01.jpg scan_box=493,1231,645,1302 size=700x327
2026-12-03 08:52:20 UTC  CROP  P24 P24_c01.jpg scan_box=677,1213,850,1293 size=700x324
2026-12-03 08:52:20 UTC  CROP  P25 P25_c01.jpg scan_box=853,1199,1029,1284 size=700x338
2026-12-03 08:52:20 UTC  CROP  P26 P26_c01.jpg scan_box=1258,1181,1468,1260 size=700x263
2026-12-03 08:52:20 UTC  CROP  P27 P27_c01.jpg scan_box=982,1275,1074,1351 size=700x578
2026-12-03 08:52:20 UTC  CROP  P28 P28_c01.jpg scan_box=527,1385,749,1467 size=700x259
2026-12-03 08:52:20 UTC  CROP  P30 P30_c01.jpg scan_box=336,1783,480,1861 size=700x379
2026-12-03 08:52:21 UTC  CROP  P31 P31_c01.jpg scan_box=709,1818,871,1889 size=700x307
2026-12-03 08:52:21 UTC  CROP  P32 P32_c01.jpg scan_box=1053,1794,1357,1873 size=700x182
2026-12-03 08:52:21 UTC  CROP  P33 P33_c01.jpg scan_box=334,1882,647,1992 size=700x246
2026-12-03 08:52:21 UTC  CROP  P34 P34_c01.jpg scan_box=661,2016,752,2101 size=700x654
2026-12-03 08:52:21 UTC  CROP  P35 P35_c01.jpg scan_box=707,2069,1065,2146 size=700x151
2026-12-03 08:52:21 UTC  CROP  P36 P36_c01.jpg scan_box=661,2127,747,2218 size=662x700
2026-12-03 08:52:22 UTC  CROP  P37 P37_c01.jpg scan_box=1118,2149,1601,2212 size=700x91
2026-12-03 08:52:22 UTC  CROP  P38 P38_c01.jpg scan_box=554,2221,719,2300 size=700x335
2026-12-03 08:52:22 UTC  CROP  P39 P39_c01.jpg scan_box=1130,2251,1468,2311 size=700x124
2026-12-03 08:52:22 UTC  CROP  P40 P40_c01.jpg scan_box=7,953,309,1269 size=669x700
2026-12-03 08:52:22 UTC  CROP  P41 P41_c01.jpg scan_box=24,734,266,889 size=700x448
2026-12-03 08:53:25 UTC  CROP  P01 P01_c02.jpg scan_box=1281,20,1544,93 size=700x194
2026-12-03 08:53:25 UTC  CROP  P05 P05_c01.jpg scan_box=546,335,784,424 size=700x262
2026-12-03 08:53:25 UTC  CROP  P10 P10_c02.jpg scan_box=1039,591,1536,705 size=700x161
2026-12-03 08:53:26 UTC  CROP  P40 P40_c02.jpg scan_box=13,767,311,1385 size=338x700 on=G02
2026-12-03 08:55:00 UTC  READINGS  places=37 letters=73 seen_sha256=f5ac9c43d63510020a397c35e4f86de1404a03a41e0b53a074846011cd632281
2026-12-03 08:56:54 UTC  CROP  X01 X01_c01.jpg scan_box=1151,512,1633,595 size=700x121 on=G02
2026-12-03 08:56:54 UTC  CROP  X02 X02_c01.jpg scan_box=308,1577,838,1721 size=700x190 on=G03
2026-12-03 08:58:40 UTC  APPLY  places=37 changed=19 page_sha256=82bfb59e703ef06784068dec4f4929a52e2c5d031cdc818fc66c91d63414a378 answers_sha256=d9230d890d49f1458abca081f1d5aa3a73bf3e5d49a17f31474d26416a5e52ab unknown_commands=0
2026-12-03 08:58:40 UTC  DONE  all conditions hold
```
