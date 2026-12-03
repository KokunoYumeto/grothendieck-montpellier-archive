# How the run worked: Q156x6_12_156-6_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_12_156-6_089

Page: cote 156-6, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 09:15:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:07:07 UTC  PLACES  places=27 pictures=6 his=9 placed_by_map=28
2026-12-03 09:08:42 UTC  CROP  P01 P01_c01.jpg scan_box=459,100,1118,169 size=700x73
2026-12-03 09:08:42 UTC  CROP  P02 P02_c01.jpg scan_box=845,166,1028,238 size=700x275
2026-12-03 09:08:42 UTC  CROP  P03 P03_c01.jpg scan_box=1168,246,1474,313 size=700x153
2026-12-03 09:08:42 UTC  CROP  P04 P04_c01.jpg scan_box=692,346,767,404 size=700x541
2026-12-03 09:08:42 UTC  CROP  P05 P05_c01.jpg scan_box=1268,325,1459,390 size=700x238
2026-12-03 09:08:42 UTC  CROP  P06 P06_c01.jpg scan_box=434,393,584,495 size=700x476
2026-12-03 09:08:43 UTC  CROP  P07 P07_c01.jpg scan_box=782,515,1134,591 size=700x151
2026-12-03 09:08:43 UTC  CROP  P08 P08_c01.jpg scan_box=882,587,1365,677 size=700x130 on=G02
2026-12-03 09:08:43 UTC  CROP  P09 P09_c01.jpg scan_box=1489,531,1569,613 size=683x700 on=G02
2026-12-03 09:08:43 UTC  CROP  P10 P10_c01.jpg scan_box=423,646,615,737 size=700x332
2026-12-03 09:08:43 UTC  CROP  P11 P11_c01.jpg scan_box=586,634,1001,768 size=700x226
2026-12-03 09:08:43 UTC  CROP  P13 P13_c01.jpg scan_box=806,681,1070,750 size=700x183
2026-12-03 09:08:43 UTC  CROP  P14 P14_c01.jpg scan_box=1118,651,1640,757 size=700x142
2026-12-03 09:08:44 UTC  CROP  P15 P15_c01.jpg scan_box=694,740,996,789 size=700x114
2026-12-03 09:08:44 UTC  CROP  P16 P16_c01.jpg scan_box=352,815,510,908 size=700x412
2026-12-03 09:09:08 UTC  CROP  P17 P17_c01.jpg scan_box=245,1046,302,1103 size=700x700
2026-12-03 09:09:08 UTC  CROP  P18 P18_c01.jpg scan_box=256,1179,337,1237 size=700x501
2026-12-03 09:09:08 UTC  CROP  P19 P19_c01.jpg scan_box=766,1117,972,1204 size=700x296
2026-12-03 09:09:08 UTC  CROP  P20 P20_c01.jpg scan_box=261,1338,343,1394 size=700x478
2026-12-03 09:09:08 UTC  CROP  P21 P21_c01.jpg scan_box=810,1594,1010,1697 size=700x360
2026-12-03 09:09:08 UTC  CROP  P22 P22_c01.jpg scan_box=481,1795,639,1895 size=700x443
2026-12-03 09:09:09 UTC  CROP  P23 P23_c01.jpg scan_box=1159,1923,1363,1994 size=700x244
2026-12-03 09:09:09 UTC  CROP  P24 P24_c01.jpg scan_box=265,2073,333,2148 size=635x700
2026-12-03 09:09:09 UTC  CROP  P25 P25_c01.jpg scan_box=1060,2031,1185,2105 size=700x414
2026-12-03 09:09:09 UTC  CROP  P27 P27_c01.jpg scan_box=1404,2247,1562,2329 size=700x363
2026-12-03 09:09:09 UTC  CROP  P28 P28_c01.jpg scan_box=808,2299,1377,2342 size=700x53
2026-12-03 09:09:09 UTC  CROP  P29 P29_c01.jpg scan_box=9,677,404,1114 size=633x700
2026-12-03 09:10:29 UTC  CROP  P16 P16_c02.jpg scan_box=345,849,492,922 size=700x348
2026-12-03 09:10:29 UTC  CROP  P28 P28_c02.jpg scan_box=577,2296,819,2344 size=700x139
2026-12-03 09:10:29 UTC  CROP  P29 P29_c02.jpg scan_box=0,586,531,1025 size=700x579 on=page.jpg
2026-12-03 09:11:23 UTC  READINGS  places=27 letters=52 seen_sha256=cc20ecc1bdca386db55cbd2c87838614cf7328d266f82a4405b9e4be0b2c585e
2026-12-03 09:15:36 UTC  APPLY  places=27 changed=15 page_sha256=d4107b4031fbf8a1697c4c40327592e4df315750e6e969a27cd62809c03d1744 answers_sha256=6510db6964ddf70d843ed0c8ccb9e78fa2b1f0f55c1729abfa6f52c9b9f1d874 unknown_commands=0
2026-12-03 09:15:36 UTC  DONE  all conditions hold
```
