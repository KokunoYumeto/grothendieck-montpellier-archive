# How the run worked: Q28_01_28_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_01_28_005

Page: cote 28, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:22:08 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=30
2026-12-03 14:23:29 UTC  CROP  P03 P03_c01.jpg scan_box=326,151,467,224 size=700x362
2026-12-03 14:23:30 UTC  CROP  P04 P04_c01.jpg scan_box=492,222,819,293 size=700x152
2026-12-03 14:23:30 UTC  CROP  P05 P05_c01.jpg scan_box=491,284,763,371 size=700x224
2026-12-03 14:23:30 UTC  CROP  P06 P06_c01.jpg scan_box=1119,273,1587,367 size=700x141
2026-12-03 14:23:30 UTC  CROP  P07 P07_c01.jpg scan_box=304,373,448,450 size=700x374
2026-12-03 14:23:30 UTC  CROP  P09 P09_c01.jpg scan_box=325,606,656,703 size=700x205
2026-12-03 14:23:30 UTC  CROP  P10 P10_c01.jpg scan_box=932,570,1104,683 size=700x460
2026-12-03 14:23:30 UTC  CROP  P11 P11_c01.jpg scan_box=348,693,644,761 size=700x161
2026-12-03 14:23:31 UTC  CROP  P12 P12_c01.jpg scan_box=981,687,1236,776 size=700x244
2026-12-03 14:23:31 UTC  CROP  P13 P13_c01.jpg scan_box=1289,687,1615,760 size=700x157
2026-12-03 14:23:31 UTC  CROP  P15 P15_c01.jpg scan_box=505,963,611,1038 size=700x495
2026-12-03 14:23:31 UTC  CROP  P16 P16_c01.jpg scan_box=648,956,964,1043 size=700x193
2026-12-03 14:23:31 UTC  CROP  P17 P17_c01.jpg scan_box=1016,961,1100,1026 size=700x542
2026-12-03 14:23:31 UTC  CROP  P18 P18_c01.jpg scan_box=1555,944,1653,1029 size=700x607
2026-12-03 14:23:31 UTC  CROP  P19 P19_c01.jpg scan_box=498,1042,621,1117 size=700x427
2026-12-03 14:23:32 UTC  CROP  P20 P20_c01.jpg scan_box=341,1126,426,1192 size=700x544
2026-12-03 14:23:32 UTC  CROP  P21 P21_c01.jpg scan_box=477,1115,847,1198 size=700x157
2026-12-03 14:23:32 UTC  CROP  P24 P24_c01.jpg scan_box=347,1374,696,1442 size=700x136
2026-12-03 14:23:32 UTC  CROP  P25 P25_c01.jpg scan_box=1353,1550,1627,1667 size=700x299
2026-12-03 14:23:32 UTC  CROP  P26 P26_c01.jpg scan_box=302,1758,547,1834 size=700x217
2026-12-03 14:23:32 UTC  CROP  P27 P27_c01.jpg scan_box=453,1796,670,1881 size=700x274
2026-12-03 14:23:32 UTC  CROP  P28 P28_c01.jpg scan_box=911,1802,1099,1869 size=700x249
2026-12-03 14:23:33 UTC  CROP  P29 P29_c01.jpg scan_box=624,1885,1162,1969 size=700x109
2026-12-03 14:23:33 UTC  CROP  P30 P30_c01.jpg scan_box=769,1960,871,2021 size=700x419
2026-12-03 14:25:27 UTC  CROP  P20 P20_c02.jpg scan_box=817,1804,882,1862 size=700x625 on=G04
2026-12-03 14:25:28 UTC  CROP  X01 X01_c01.jpg scan_box=333,2051,954,2140 size=700x100 on=page.jpg
2026-12-03 14:25:28 UTC  CROP  X01 X01_c02.jpg scan_box=946,2048,1609,2144 size=700x101 on=page.jpg
2026-12-03 14:26:11 UTC  CROP  P24 P24_c02.jpg scan_box=546,1302,837,1372 size=700x168
2026-12-03 14:26:57 UTC  READINGS  places=26 letters=52 seen_sha256=21d81e0f3587c8090be1f8b810824491c9ff26a60e213dab3d09368cc5c9bf8e
2026-12-03 14:29:02 UTC  APPLY  places=26 changed=7 page_sha256=b47b4eed9c990bd9758eb372cdfe3be4f7a552dd78f605c7e75e8e515a91fb55 answers_sha256=2a0295143e5193cf52f549e71a90b113edcdee972a58530a5324c285ed711f19 unknown_commands=0
2026-12-03 14:29:02 UTC  DONE  all conditions hold
2026-12-03 14:36:13 UTC  DONE  all conditions hold
2026-12-03 14:46:22 UTC  DONE  all conditions hold
```
