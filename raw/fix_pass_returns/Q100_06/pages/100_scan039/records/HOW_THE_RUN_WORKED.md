# How the run worked: Q100_06_100_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_06_100_039

Page: cote 100, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:58:29 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=26
2026-12-02 08:59:35 UTC  CROP  P01 P01_c01.jpg scan_box=207,65,295,133 size=700x541
2026-12-02 08:59:35 UTC  CROP  P06 P06_c01.jpg scan_box=987,400,1326,488 size=700x182
2026-12-02 08:59:35 UTC  CROP  P07 P07_c01.jpg scan_box=1373,421,1597,481 size=700x188
2026-12-02 08:59:35 UTC  CROP  P08 P08_c01.jpg scan_box=733,487,1212,568 size=700x118
2026-12-02 08:59:35 UTC  CROP  P11 P11_c01.jpg scan_box=268,799,472,875 size=700x261
2026-12-02 08:59:36 UTC  CROP  P12 P12_c01.jpg scan_box=884,766,1064,827 size=700x237
2026-12-02 08:59:36 UTC  CROP  P14 P14_c01.jpg scan_box=1066,849,1159,912 size=700x474
2026-12-02 08:59:36 UTC  CROP  P15 P15_c01.jpg scan_box=659,1003,1141,1087 size=700x122
2026-12-02 08:59:36 UTC  CROP  P16 P16_c01.jpg scan_box=1403,980,1627,1063 size=700x259
2026-12-02 08:59:36 UTC  CROP  P17 P17_c01.jpg scan_box=1478,1061,1613,1148 size=700x451
2026-12-02 08:59:36 UTC  CROP  P18 P18_c01.jpg scan_box=580,1176,693,1264 size=700x545
2026-12-02 08:59:36 UTC  CROP  P19 P19_c01.jpg scan_box=238,1317,470,1391 size=700x223
2026-12-02 08:59:37 UTC  CROP  P20 P20_c01.jpg scan_box=1151,1256,1283,1329 size=700x387
2026-12-02 08:59:37 UTC  CROP  P21 P21_c01.jpg scan_box=387,1566,715,1646 size=700x171
2026-12-02 08:59:37 UTC  CROP  P22 P22_c01.jpg scan_box=956,1460,1368,1542 size=700x139
2026-12-02 08:59:37 UTC  CROP  P23 P23_c01.jpg scan_box=257,1688,476,1771 size=700x265
2026-12-02 08:59:37 UTC  CROP  P24 P24_c01.jpg scan_box=263,1786,342,1850 size=700x567
2026-12-02 08:59:37 UTC  CROP  P25 P25_c01.jpg scan_box=1227,1701,1361,1768 size=700x350
2026-12-02 08:59:37 UTC  CROP  P26 P26_c01.jpg scan_box=583,1822,973,1921 size=700x178
2026-12-02 08:59:38 UTC  CROP  X01 X01_c01.jpg scan_box=1218,138,1357,200 size=700x312 on=G01
2026-12-02 09:00:43 UTC  CROP  P08 P08_c02.jpg scan_box=992,479,1098,564 size=700x561
2026-12-02 09:00:44 UTC  CROP  P22 P22_c02.jpg scan_box=1175,1517,1635,1607 size=700x137
2026-12-02 09:01:19 UTC  READINGS  places=19 letters=38 seen_sha256=4771883050f1434ff5129ffb4cc97a03b1830e411a893be7aa1155ee3f759b0a
2026-12-02 09:04:30 UTC  APPLY  places=19 changed=7 page_sha256=b4e4cf6c8544b966ecaba1996d45aa843abba2edd21faf1dfc6ddc6300d62682 answers_sha256=b418ec863b976a1f7e5ce0efd6a17b8033ecda987fcfb98d9f72c9d833184a6b unknown_commands=0
2026-12-02 09:04:30 UTC  DONE  all conditions hold
2026-12-02 09:19:55 UTC  DONE  all conditions hold
```
