# How the run worked: Q73_01_73_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_01_73_006

Page: cote 73, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:20 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=37
2026-12-02 12:00:03 UTC  CROP  P01 P01_c01.jpg scan_box=102,88,380,346 size=700x650
2026-12-02 12:00:03 UTC  CROP  P03 P03_c01.jpg scan_box=505,149,973,224 size=700x112
2026-12-02 12:00:03 UTC  CROP  P03 P03_c02.jpg scan_box=1257,196,1554,256 size=700x141
2026-12-02 12:00:04 UTC  CROP  P04 P04_c01.jpg scan_box=1034,307,1237,429 size=700x421
2026-12-02 12:00:04 UTC  CROP  P05 P05_c01.jpg scan_box=414,424,560,473 size=700x235
2026-12-02 12:00:04 UTC  CROP  P05 P05_c02.jpg scan_box=479,492,808,592 size=700x213
2026-12-02 12:00:04 UTC  CROP  P09 P09_c01.jpg scan_box=1142,831,1346,922 size=700x312
2026-12-02 12:00:04 UTC  CROP  P10 P10_c01.jpg scan_box=914,914,1013,984 size=700x495
2026-12-02 12:00:04 UTC  CROP  P11 P11_c01.jpg scan_box=1035,919,1149,978 size=700x362
2026-12-02 12:00:05 UTC  CROP  P13 P13_c01.jpg scan_box=389,1060,459,1137 size=636x700
2026-12-02 12:00:05 UTC  CROP  P14 P14_c01.jpg scan_box=454,1064,564,1125 size=700x388
2026-12-02 12:00:05 UTC  CROP  P16 P16_c01.jpg scan_box=1304,1053,1383,1138 size=651x700
2026-12-02 12:00:05 UTC  CROP  P17 P17_c01.jpg scan_box=163,1140,262,1203 size=700x445
2026-12-02 12:00:05 UTC  CROP  P20 P20_c01.jpg scan_box=779,1161,970,1275 size=700x418
2026-12-02 12:00:06 UTC  CROP  P22 P22_c01.jpg scan_box=1159,1179,1307,1254 size=700x355
2026-12-02 12:00:06 UTC  CROP  P25 P25_c01.jpg scan_box=356,1495,875,1588 size=700x125
2026-12-02 12:00:06 UTC  CROP  P25 P25_c02.jpg scan_box=1263,1385,1604,1514 size=700x265
2026-12-02 12:00:06 UTC  CROP  P25 P25_c03.jpg scan_box=1226,1575,1522,1650 size=700x177
2026-12-02 12:00:06 UTC  CROP  P27 P27_c01.jpg scan_box=636,1882,909,2076 size=700x497
2026-12-02 12:00:06 UTC  CROP  P27 P27_c02.jpg scan_box=1309,1898,1637,2085 size=700x399
2026-12-02 12:00:07 UTC  CROP  P28 P28_c01.jpg scan_box=702,2099,906,2181 size=700x281
2026-12-02 12:00:07 UTC  CROP  P29 P29_c01.jpg scan_box=912,2097,1059,2172 size=700x357
2026-12-02 12:00:07 UTC  CROP  P30 P30_c01.jpg scan_box=892,2132,1207,2198 size=700x147
2026-12-02 12:00:07 UTC  CROP  P31 P31_c01.jpg scan_box=1161,2171,1250,2253 size=700x645
2026-12-02 12:00:07 UTC  CROP  P32 P32_c01.jpg scan_box=1244,2167,1351,2239 size=700x471
2026-12-02 12:00:07 UTC  CROP  P34 P34_c01.jpg scan_box=1294,2243,1460,2299 size=700x236
2026-12-02 12:00:08 UTC  CROP  P35 P35_c01.jpg scan_box=1445,2247,1535,2302 size=700x428
2026-12-02 12:00:08 UTC  CROP  P36 P36_c01.jpg scan_box=902,2282,1106,2351 size=700x237
2026-12-02 12:00:08 UTC  CROP  P37 P37_c01.jpg scan_box=1369,2286,1665,2352 size=700x156
2026-12-02 12:02:10 UTC  READINGS  places=24 letters=47 seen_sha256=8ff1aba698b9076d2de6932a543fa0ea62f94ce4b31ddb6b686d157b076d591b
2026-12-02 12:04:27 UTC  CROP  X01 X01_c01.jpg scan_box=1318,2284,1470,2344 size=700x276 on=G08
2026-12-02 12:06:34 UTC  APPLY  places=24 changed=14 page_sha256=f1a722d56b5b168dcd79b73ac1baa17c22790c0b5498a61e83e9eb463041bfbe answers_sha256=3c09a7d96686146524923eb7ff6948e5443630e5a21b6a76d4a17709bccb27ee unknown_commands=0
2026-12-02 12:06:34 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
