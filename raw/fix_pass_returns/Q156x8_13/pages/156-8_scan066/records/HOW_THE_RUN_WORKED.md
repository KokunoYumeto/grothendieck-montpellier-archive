# How the run worked: Q156x8_13_156-8_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_13_156-8_066

Page: cote 156-8, scan 66. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:07 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=31
2026-12-03 11:53:30 UTC  CROP  P01 P01_c01.jpg scan_box=427,102,786,211 size=700x213
2026-12-03 11:53:30 UTC  CROP  P03 P03_c01.jpg scan_box=522,347,661,427 size=700x403
2026-12-03 11:53:30 UTC  CROP  P04 P04_c01.jpg scan_box=1171,284,1304,405 size=700x637
2026-12-03 11:53:30 UTC  CROP  P05 P05_c01.jpg scan_box=416,449,541,511 size=700x347
2026-12-03 11:53:30 UTC  CROP  P06 P06_c01.jpg scan_box=623,429,726,512 size=700x564
2026-12-03 11:53:31 UTC  CROP  P07 P07_c01.jpg scan_box=644,543,804,618 size=700x328
2026-12-03 11:53:31 UTC  CROP  P09 P09_c01.jpg scan_box=494,624,669,736 size=700x448
2026-12-03 11:53:31 UTC  CROP  P09 P09_c02.jpg scan_box=828,599,1075,683 size=700x238
2026-12-03 11:53:31 UTC  CROP  P10 P10_c01.jpg scan_box=504,788,681,839 size=700x202
2026-12-03 11:53:31 UTC  CROP  P11 P11_c01.jpg scan_box=1020,753,1148,808 size=700x301
2026-12-03 11:53:31 UTC  CROP  P12 P12_c01.jpg scan_box=272,888,506,975 size=700x260
2026-12-03 11:53:32 UTC  CROP  P13 P13_c01.jpg scan_box=1282,840,1443,911 size=700x309
2026-12-03 11:53:32 UTC  CROP  P14 P14_c01.jpg scan_box=1276,1034,1628,1128 size=700x187
2026-12-03 11:53:32 UTC  CROP  P15 P15_c01.jpg scan_box=563,1152,838,1257 size=700x267
2026-12-03 11:53:32 UTC  CROP  P16 P16_c01.jpg scan_box=956,1139,1101,1216 size=700x372
2026-12-03 11:53:32 UTC  CROP  P17 P17_c01.jpg scan_box=288,1279,394,1362 size=700x548
2026-12-03 11:53:32 UTC  CROP  P18 P18_c01.jpg scan_box=1081,1421,1248,1511 size=700x377
2026-12-03 11:53:32 UTC  CROP  P19 P19_c01.jpg scan_box=714,1577,847,1714 size=680x700
2026-12-03 11:53:33 UTC  CROP  P20 P20_c01.jpg scan_box=1090,1607,1509,1708 size=700x169
2026-12-03 11:53:33 UTC  CROP  P22 P22_c01.jpg scan_box=587,1835,660,1921 size=594x700
2026-12-03 11:53:33 UTC  CROP  P23 P23_c01.jpg scan_box=1051,1781,1407,1865 size=700x165
2026-12-03 11:53:33 UTC  CROP  P24 P24_c01.jpg scan_box=1407,1736,1629,1846 size=700x347
2026-12-03 11:53:33 UTC  CROP  P25 P25_c01.jpg scan_box=1058,1848,1484,1970 size=700x200
2026-12-03 11:53:33 UTC  CROP  P26 P26_c01.jpg scan_box=719,1992,871,2071 size=700x364
2026-12-03 11:53:34 UTC  CROP  P26 P26_c02.jpg scan_box=1315,1974,1418,2042 size=700x462
2026-12-03 11:53:34 UTC  CROP  P27 P27_c01.jpg scan_box=333,2117,565,2202 size=700x256
2026-12-03 11:53:34 UTC  CROP  P30 P30_c01.jpg scan_box=1059,2152,1314,2208 size=700x154
2026-12-03 11:53:34 UTC  CROP  P31 P31_c01.jpg scan_box=705,2204,910,2278 size=700x253
2026-12-03 11:55:25 UTC  READINGS  places=26 letters=47 seen_sha256=bbe418d0ef8007997ba726df025feb262ea01a8c9f5349b03da81e79bf9d075e
2026-12-03 11:56:26 UTC  CROP  P06 P06_c02.jpg scan_box=737,417,870,535 size=700x621
2026-12-03 11:56:26 UTC  CROP  P09 P09_c03.jpg scan_box=1178,604,1335,671 size=700x299
2026-12-03 11:56:26 UTC  CROP  P23 P23_c02.jpg scan_box=692,1823,875,1916 size=700x356
2026-12-03 11:57:47 UTC  APPLY  places=26 changed=20 page_sha256=471ed052b5ff2fa9fe2d6741166b300794af05b67d855b1deac01ff0eec658e5 answers_sha256=3e4a245566d246b61ef7f7d328d6fb22c28d877ea3f9b9f82f2268b811929b6c unknown_commands=0
2026-12-03 11:57:47 UTC  DONE  all conditions hold
2026-12-03 12:15:44 UTC  DONE  all conditions hold
```
