# How the run worked: Q85_07_85_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_07_85_037

Page: cote 85, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 10:03:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:39:02 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=39
2026-12-02 09:40:07 UTC  CROP  P01 P01_c01.jpg scan_box=283,66,864,144 size=700x94
2026-12-02 09:40:08 UTC  CROP  P02 P02_c01.jpg scan_box=713,304,1300,402 size=700x117
2026-12-02 09:40:08 UTC  CROP  P03 P03_c01.jpg scan_box=548,557,757,614 size=700x191
2026-12-02 09:40:08 UTC  CROP  P09 P09_c01.jpg scan_box=455,837,536,902 size=700x562
2026-12-02 09:40:08 UTC  CROP  P11 P11_c01.jpg scan_box=824,914,993,994 size=700x331
2026-12-02 09:40:08 UTC  CROP  P12 P12_c01.jpg scan_box=629,1017,1006,1110 size=700x173
2026-12-02 09:40:09 UTC  CROP  P13 P13_c01.jpg scan_box=978,1028,1217,1118 size=700x264
2026-12-02 09:40:09 UTC  CROP  P14 P14_c01.jpg scan_box=1330,1028,1464,1091 size=700x329
2026-12-02 09:40:09 UTC  CROP  P16 P16_c01.jpg scan_box=807,1097,978,1153 size=700x229
2026-12-02 09:40:09 UTC  CROP  P18 P18_c01.jpg scan_box=349,1157,543,1222 size=700x235
2026-12-02 09:40:09 UTC  CROP  P22 P22_c01.jpg scan_box=813,1227,1408,1393 size=700x195
2026-12-02 09:40:10 UTC  CROP  P22 P22_c02.jpg scan_box=1325,1268,1655,1422 size=700x327
2026-12-02 09:40:10 UTC  CROP  P23 P23_c01.jpg scan_box=1241,1426,1435,1481 size=700x198
2026-12-02 09:40:10 UTC  CROP  P24 P24_c01.jpg scan_box=495,1504,726,1594 size=700x273
2026-12-02 09:40:10 UTC  CROP  P28 P28_c01.jpg scan_box=1096,1679,1447,1790 size=700x221
2026-12-02 09:40:10 UTC  CROP  P29 P29_c01.jpg scan_box=711,1759,889,1869 size=700x433 on=G05
2026-12-02 09:40:11 UTC  CROP  P30 P30_c01.jpg scan_box=1014,1824,1472,1911 size=700x133 on=G05
2026-12-02 09:40:11 UTC  CROP  P32 P32_c01.jpg scan_box=605,1998,864,2110 size=700x303
2026-12-02 09:40:11 UTC  CROP  P34 P34_c01.jpg scan_box=368,2131,497,2201 size=700x380
2026-12-02 09:40:11 UTC  CROP  P35 P35_c01.jpg scan_box=501,2123,620,2205 size=700x482
2026-12-02 09:40:12 UTC  CROP  P38 P38_c01.jpg scan_box=1360,2198,1645,2279 size=700x199
2026-12-02 09:40:12 UTC  CROP  P40 P40_c01.jpg scan_box=24,693,401,1217 size=504x700
2026-12-02 09:40:12 UTC  CROP  P41 P41_c01.jpg scan_box=21,1239,401,1873 size=420x700
2026-12-02 09:40:12 UTC  CROP  P42 P42_c01.jpg scan_box=23,1951,565,2351 size=700x517
2026-12-02 09:42:07 UTC  READINGS  places=23 letters=46 seen_sha256=8806ec2e972ba8210dff517034f95db0017219d508056c048c4b2c26ce1cab60
2026-12-02 09:43:35 UTC  CROP  P22 P22_c03.jpg scan_box=354,1401,456,1475 size=700x508
2026-12-02 09:43:35 UTC  CROP  P41 P41_c02.jpg scan_box=801,1223,1452,1414 size=700x205 on=G04
2026-12-02 09:43:35 UTC  CROP  P38 P38_c02.jpg scan_box=452,2279,911,2340 size=700x93
2026-12-02 09:43:35 UTC  CROP  P40 P40_c02.jpg scan_box=112,727,268,874 size=700x660
2026-12-02 09:43:35 UTC  CROP  X01 X01_c01.jpg scan_box=339,827,415,921 size=566x700 on=G02
2026-12-02 09:43:35 UTC  CROP  X02 X02_c01.jpg scan_box=586,933,680,999 size=700x491 on=G03
2026-12-02 09:45:54 UTC  APPLY  places=23 changed=10 page_sha256=94a483d4a346fa8561b8d1225951b418baad6cec0c7dc4141d39afa9a1dd5be7 answers_sha256=efd09c5ff566f068fa84d7eb96c6d032cb923869fc5e82190c5c94da424ea519 unknown_commands=0
2026-12-02 09:45:55 UTC  DONE  all conditions hold
2026-12-02 10:03:19 UTC  DONE  all conditions hold
```
