# How the run worked: Q1_49_1_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_49_1_071

Page: cote 1, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 13 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 8.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:16:19 UTC  PLACES  places=28 pictures=7 his=13 placed_by_map=31
2026-12-02 08:19:56 UTC  CROP  P01 P01_c01.jpg scan_box=102,8,265,94 size=700x369 on=page.jpg
2026-12-02 08:19:56 UTC  CROP  P02 P02_c01.jpg scan_box=1014,144,1162,236 size=700x435
2026-12-02 08:19:57 UTC  CROP  P03 P03_c01.jpg scan_box=786,284,891,348 size=700x427
2026-12-02 08:19:57 UTC  CROP  P04 P04_c01.jpg scan_box=599,362,764,432 size=700x297
2026-12-02 08:19:57 UTC  CROP  P05 P05_c01.jpg scan_box=492,414,1016,475 size=700x81
2026-12-02 08:19:57 UTC  CROP  P06 P06_c01.jpg scan_box=283,493,478,586 size=700x334
2026-12-02 08:19:57 UTC  CROP  P07 P07_c01.jpg scan_box=674,510,837,673 size=700x700
2026-12-02 08:19:57 UTC  CROP  P08 P08_c01.jpg scan_box=1167,480,1744,588 size=700x131
2026-12-02 08:19:58 UTC  CROP  P09 P09_c01.jpg scan_box=298,673,521,757 size=700x264
2026-12-02 08:19:58 UTC  CROP  P10 P10_c01.jpg scan_box=656,687,1141,759 size=700x104
2026-12-02 08:19:58 UTC  CROP  P11 P11_c01.jpg scan_box=888,757,1170,843 size=700x213
2026-12-02 08:19:58 UTC  CROP  P11 P11_c02.jpg scan_box=1429,760,1618,852 size=700x341
2026-12-02 08:19:58 UTC  CROP  P12 P12_c01.jpg scan_box=369,924,553,999 size=700x285
2026-12-02 08:19:58 UTC  CROP  P13 P13_c01.jpg scan_box=870,908,1043,1004 size=700x388
2026-12-02 08:19:59 UTC  CROP  P14 P14_c01.jpg scan_box=596,1002,794,1082 size=700x283
2026-12-02 08:19:59 UTC  CROP  P14 P14_c02.jpg scan_box=899,992,1257,1083 size=700x178
2026-12-02 08:19:59 UTC  CROP  P15 P15_c01.jpg scan_box=574,1081,740,1177 size=700x405
2026-12-02 08:19:59 UTC  CROP  P15 P15_c02.jpg scan_box=806,1085,1009,1176 size=700x314
2026-12-02 08:19:59 UTC  CROP  P16 P16_c01.jpg scan_box=388,1184,601,1271 size=700x286
2026-12-02 08:19:59 UTC  CROP  P17 P17_c01.jpg scan_box=722,1163,919,1301 size=700x490
2026-12-02 08:19:59 UTC  CROP  P18 P18_c01.jpg scan_box=913,1345,1060,1426 size=700x386
2026-12-02 08:20:00 UTC  CROP  P18 P18_c02.jpg scan_box=648,1339,718,1432 size=527x700
2026-12-02 08:20:00 UTC  CROP  P23 P23_c01.jpg scan_box=925,1617,1015,1716 size=636x700
2026-12-02 08:20:00 UTC  CROP  P24 P24_c01.jpg scan_box=877,1789,1011,1925 size=690x700
2026-12-02 08:20:00 UTC  CROP  P24 P24_c02.jpg scan_box=1013,1774,1308,1859 size=700x202
2026-12-02 08:20:00 UTC  CROP  P25 P25_c01.jpg scan_box=1170,1910,1275,2015 size=700x700
2026-12-02 08:20:00 UTC  CROP  P25 P25_c02.jpg scan_box=1274,1907,1586,1988 size=700x182
2026-12-02 08:20:01 UTC  CROP  P26 P26_c01.jpg scan_box=652,2026,812,2101 size=700x328 on=G06
2026-12-02 08:20:01 UTC  CROP  P27 P27_c01.jpg scan_box=894,2021,1011,2099 size=700x467 on=G06
2026-12-02 08:20:01 UTC  CROP  P28 P28_c01.jpg scan_box=599,2237,1116,2330 size=700x126
2026-12-02 08:20:01 UTC  CROP  P29 P29_c01.jpg scan_box=834,2322,1084,2445 size=700x344
2026-12-02 08:20:01 UTC  CROP  P29 P29_c02.jpg scan_box=1216,2324,1494,2436 size=700x282
2026-12-02 08:20:02 UTC  CROP  P30 P30_c01.jpg scan_box=452,2483,686,2569 size=700x257
2026-12-02 08:20:02 UTC  CROP  P31 P31_c01.jpg scan_box=879,2488,1291,2566 size=700x133
2026-12-02 08:20:02 UTC  CROP  P33 P33_c01.jpg scan_box=1459,1788,1759,1878 size=700x210 on=page.jpg
2026-12-02 08:20:02 UTC  CROP  P33 P33_c02.jpg scan_box=1259,1854,1741,1947 size=700x135 on=G05
2026-12-02 08:22:31 UTC  CROP  P29 P29_c03.jpg scan_box=1068,2317,1307,2415 size=700x287
2026-12-02 08:22:31 UTC  CROP  X01 X01_c01.jpg scan_box=978,1552,1133,1633 size=700x366 on=G04
2026-12-02 08:23:44 UTC  READINGS  places=28 letters=55 seen_sha256=8f5cce2fec7936ae5bb7630d56eb51a77d4a40f97f4fa2ec594a714d59dfb1b9
2026-12-02 08:27:30 UTC  CROP  P27 P27_c02.jpg scan_box=1003,2023,1250,2094 size=700x201 on=G06
2026-12-02 08:31:07 UTC  CROP  P25 P25_c03.jpg scan_box=879,1906,981,1974 size=700x467
2026-12-02 08:34:23 UTC  APPLY  places=28 changed=12 page_sha256=feae98c0bcc2a3efa3435e0662e99bc79fc9b88cdb0bb4b04973785c1cb0f574 answers_sha256=82b10fe2ca969c8ad5740269d6728688f9bddc4e6c32a00cb813a3806b1cbe22 unknown_commands=0
2026-12-02 08:34:23 UTC  DONE  all conditions hold
2026-12-02 09:02:21 UTC  DONE  all conditions hold
```
