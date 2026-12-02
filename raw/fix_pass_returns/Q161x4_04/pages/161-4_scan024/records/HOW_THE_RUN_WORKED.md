# How the run worked: Q161x4_04_161-4_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_04_161-4_024

Page: cote 161-4, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 5 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 25 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 29 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:14 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=47
2026-12-02 08:52:14 UTC  CROP  P01 P01_c01.jpg scan_box=262,9,524,63 size=700x144
2026-12-02 08:52:14 UTC  CROP  P01 P01_c02.jpg scan_box=586,15,668,68 size=700x452
2026-12-02 08:52:14 UTC  CROP  P02 P02_c01.jpg scan_box=455,59,764,113 size=700x122
2026-12-02 08:52:14 UTC  CROP  P03 P03_c01.jpg scan_box=166,49,370,147 size=700x336
2026-12-02 08:52:14 UTC  CROP  P04 P04_c01.jpg scan_box=362,140,513,193 size=700x246
2026-12-02 08:52:15 UTC  CROP  P05 P05_c01.jpg scan_box=181,247,429,325 size=700x220 on=G02
2026-12-02 08:52:15 UTC  CROP  P06 P06_c01.jpg scan_box=166,331,701,419 size=700x115
2026-12-02 08:52:15 UTC  CROP  P06 P06_c02.jpg scan_box=656,436,1206,527 size=700x116
2026-12-02 08:52:15 UTC  CROP  P07 P07_c01.jpg scan_box=170,618,249,715 size=570x700
2026-12-02 08:52:15 UTC  CROP  P08 P08_c01.jpg scan_box=567,635,702,701 size=700x342
2026-12-02 08:52:15 UTC  CROP  P10 P10_c01.jpg scan_box=901,645,1034,708 size=700x332 on=G03
2026-12-02 08:52:15 UTC  CROP  P11 P11_c01.jpg scan_box=1023,650,1247,708 size=700x181 on=G03
2026-12-02 08:52:16 UTC  CROP  P12 P12_c01.jpg scan_box=1183,703,1254,769 size=700x651
2026-12-02 08:52:16 UTC  CROP  P15 P15_c01.jpg scan_box=1114,731,1220,788 size=700x376
2026-12-02 08:52:16 UTC  CROP  P16 P16_c01.jpg scan_box=141,773,205,823 size=700x547
2026-12-02 08:52:16 UTC  CROP  P18 P18_c01.jpg scan_box=263,815,434,876 size=700x250
2026-12-02 08:52:16 UTC  CROP  P19 P19_c01.jpg scan_box=647,826,780,866 size=700x211
2026-12-02 08:52:16 UTC  CROP  P20 P20_c01.jpg scan_box=757,823,1254,874 size=700x72
2026-12-02 08:52:16 UTC  CROP  P21 P21_c01.jpg scan_box=207,845,406,904 size=700x208
2026-12-02 08:52:17 UTC  CROP  P22 P22_c01.jpg scan_box=403,851,898,904 size=700x75
2026-12-02 08:52:17 UTC  CROP  P23 P23_c01.jpg scan_box=271,895,508,940 size=700x133
2026-12-02 08:52:17 UTC  CROP  P24 P24_c01.jpg scan_box=521,896,612,940 size=700x338
2026-12-02 08:52:17 UTC  CROP  P25 P25_c01.jpg scan_box=837,887,1133,953 size=700x156
2026-12-02 08:52:17 UTC  CROP  P27 P27_c01.jpg scan_box=459,1014,711,1072 size=700x161
2026-12-02 08:52:17 UTC  CROP  P28 P28_c01.jpg scan_box=981,1016,1178,1063 size=700x167
2026-12-02 08:52:17 UTC  CROP  P30 P30_c01.jpg scan_box=409,1067,630,1112 size=700x143
2026-12-02 08:52:18 UTC  CROP  P32 P32_c01.jpg scan_box=675,1110,857,1176 size=700x254
2026-12-02 08:52:18 UTC  CROP  P33 P33_c01.jpg scan_box=670,1100,1042,1180 size=700x151
2026-12-02 08:52:18 UTC  CROP  P34 P34_c01.jpg scan_box=1062,1201,1308,1277 size=700x216
2026-12-02 08:52:18 UTC  CROP  P36 P36_c01.jpg scan_box=274,1329,491,1388 size=700x190
2026-12-02 08:52:18 UTC  CROP  P37 P37_c01.jpg scan_box=636,1328,854,1383 size=700x177
2026-12-02 08:52:18 UTC  CROP  P38 P38_c01.jpg scan_box=311,1373,913,1433 size=700x70
2026-12-02 08:52:18 UTC  CROP  P39 P39_c01.jpg scan_box=196,1437,509,1497 size=700x134
2026-12-02 08:52:19 UTC  CROP  P41 P41_c01.jpg scan_box=148,1487,317,1536 size=700x203
2026-12-02 08:52:19 UTC  CROP  P43 P43_c01.jpg scan_box=861,1488,958,1535 size=700x339
2026-12-02 08:52:19 UTC  CROP  P44 P44_c01.jpg scan_box=973,1489,1288,1560 size=700x158 on=G06
2026-12-02 08:52:19 UTC  CROP  P46 P46_c01.jpg scan_box=1213,1529,1308,1588 size=700x435
2026-12-02 08:52:19 UTC  CROP  P47 P47_c01.jpg scan_box=413,1523,915,1602 size=700x110
2026-12-02 08:52:19 UTC  CROP  P47 P47_c02.jpg scan_box=942,1549,1326,1662 size=700x206
2026-12-02 08:52:19 UTC  CROP  P48 P48_c01.jpg scan_box=859,37,1293,195 size=700x255 on=G01
2026-12-02 08:52:20 UTC  CROP  P49 P49_c01.jpg scan_box=19,722,184,952 size=502x700 on=G03
2026-12-02 08:54:42 UTC  READINGS  places=38 letters=76 seen_sha256=6e926381e9cfcb755595b41463f2e9693564502863f9a9caee47ed956343dc10
2026-12-02 08:56:37 UTC  CROP  P25 P25_c02.jpg scan_box=1041,868,1125,942 size=700x617
2026-12-02 08:56:38 UTC  CROP  P18 P18_c02.jpg scan_box=1138,774,1311,830 size=700x227
2026-12-02 08:56:38 UTC  CROP  X01 X01_c01.jpg scan_box=672,1107,863,1178 size=700x260 on=G04
2026-12-02 08:56:38 UTC  CROP  X02 X02_c01.jpg scan_box=734,1257,884,1322 size=700x303 on=G04
2026-12-02 09:00:12 UTC  APPLY  places=38 changed=10 page_sha256=7f6956524bde4a3ee0361658c7a60cfdb4af79425ffdba69ab6c1690652df06a answers_sha256=125d3f9a132a7811f115bc6356695b653cc6a453e68d0ee26ad0dc0614b6e89b unknown_commands=0
2026-12-02 09:00:12 UTC  DONE  all conditions hold
2026-12-02 09:01:41 UTC  DONE  all conditions hold
```
