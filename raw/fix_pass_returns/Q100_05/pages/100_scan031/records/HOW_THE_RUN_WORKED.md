# How the run worked: Q100_05_100_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_05_100_031

Page: cote 100, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 20:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:58:15 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=45
2026-12-02 19:59:46 UTC  CROP  P03 P03_c01.jpg scan_box=664,244,763,314 size=700x495
2026-12-02 19:59:47 UTC  CROP  P06 P06_c01.jpg scan_box=476,499,768,590 size=700x218
2026-12-02 19:59:47 UTC  CROP  P09 P09_c01.jpg scan_box=524,610,770,699 size=700x253
2026-12-02 19:59:48 UTC  CROP  P11 P11_c01.jpg scan_box=1591,671,1693,758 size=700x597
2026-12-02 19:59:48 UTC  CROP  P12 P12_c01.jpg scan_box=1208,716,1459,763 size=700x131
2026-12-02 19:59:49 UTC  CROP  P13 P13_c01.jpg scan_box=1229,740,1624,812 size=700x128
2026-12-02 19:59:49 UTC  CROP  P18 P18_c01.jpg scan_box=306,1018,499,1100 size=700x297
2026-12-02 19:59:50 UTC  CROP  P20 P20_c01.jpg scan_box=1392,1009,1723,1073 size=700x135
2026-12-02 19:59:50 UTC  CROP  P21 P21_c01.jpg scan_box=608,1091,783,1173 size=700x328
2026-12-02 19:59:50 UTC  CROP  P22 P22_c01.jpg scan_box=810,1085,1177,1186 size=700x193
2026-12-02 19:59:51 UTC  CROP  P24 P24_c01.jpg scan_box=1017,1144,1420,1249 size=700x182
2026-12-02 19:59:51 UTC  CROP  P25 P25_c01.jpg scan_box=641,1276,831,1337 size=700x225
2026-12-02 19:59:52 UTC  CROP  P27 P27_c01.jpg scan_box=621,1328,846,1396 size=700x212
2026-12-02 19:59:52 UTC  CROP  P28 P28_c01.jpg scan_box=883,1318,1289,1398 size=700x138
2026-12-02 19:59:53 UTC  CROP  P30 P30_c01.jpg scan_box=677,1387,866,1480 size=700x344
2026-12-02 19:59:53 UTC  CROP  P32 P32_c01.jpg scan_box=354,1590,468,1638 size=700x295
2026-12-02 19:59:53 UTC  CROP  P33 P33_c01.jpg scan_box=503,1570,756,1634 size=700x177
2026-12-02 19:59:54 UTC  CROP  P35 P35_c01.jpg scan_box=931,1518,1245,1621 size=700x230
2026-12-02 19:59:54 UTC  CROP  P36 P36_c01.jpg scan_box=709,1653,939,1731 size=700x237
2026-12-02 19:59:55 UTC  CROP  P38 P38_c01.jpg scan_box=352,1774,477,1837 size=700x353
2026-12-02 19:59:55 UTC  CROP  P41 P41_c01.jpg scan_box=565,1910,774,1977 size=700x224
2026-12-02 19:59:56 UTC  CROP  P42 P42_c01.jpg scan_box=608,2018,753,2078 size=700x290
2026-12-02 19:59:56 UTC  CROP  P43 P43_c01.jpg scan_box=1040,2057,1200,2115 size=700x254
2026-12-02 19:59:57 UTC  CROP  P44 P44_c01.jpg scan_box=1282,2021,1405,2101 size=700x455
2026-12-02 19:59:57 UTC  CROP  P46 P46_c01.jpg scan_box=21,1070,329,1332 size=700x595
2026-12-02 19:59:57 UTC  CROP  P46 P46_c02.jpg scan_box=21,1289,347,1520 size=700x496
2026-12-02 19:59:58 UTC  CROP  P47 P47_c01.jpg scan_box=21,1505,344,1901 size=571x700
2026-12-02 20:01:34 UTC  READINGS  places=27 letters=53 seen_sha256=b0d9113008c679fb41605c66cb6dee3a05a3c68ac175611a72a54e297cc7f9a2
2026-12-02 20:03:36 UTC  CROP  P11 P11_c02.jpg scan_box=1302,672,1517,744 size=700x234
2026-12-02 20:03:36 UTC  CROP  P46 P46_c03.jpg scan_box=192,1148,306,1223 size=700x461
2026-12-02 20:03:37 UTC  CROP  X01 X01_c01.jpg scan_box=983,484,1248,575 size=700x240 on=G02
2026-12-02 20:03:37 UTC  CROP  X02 X02_c01.jpg scan_box=425,1019,740,1090 size=700x158 on=G03
2026-12-02 20:07:14 UTC  APPLY  places=27 changed=12 page_sha256=a7500ea5a2cf453c19253490eddc8ebf2c1ac98c60585cd716426e4bb151d8ce answers_sha256=0a22d9ed8ef366aec597e854b2312a184fa669a3014e01d2415fc8eebadf9880 unknown_commands=0
2026-12-02 20:07:14 UTC  DONE  all conditions hold
2026-12-02 20:08:34 UTC  DONE  all conditions hold
```
