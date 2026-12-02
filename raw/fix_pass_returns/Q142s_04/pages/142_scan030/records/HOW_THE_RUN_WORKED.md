# How the run worked: Q142s_04_142_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_04_142_030

Page: cote 142, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:04:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:54 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=27
2026-12-02 15:58:21 UTC  CROP  P08 P08_c01.jpg scan_box=297,398,364,458 size=700x627 on=M01
2026-12-02 15:58:21 UTC  CROP  P10 P10_c01.jpg scan_box=83,504,144,565 size=700x700 on=M01
2026-12-02 15:58:22 UTC  CROP  P12 P12_c01.jpg scan_box=505,355,597,428 size=700x555 on=M01
2026-12-02 15:58:22 UTC  CROP  P13 P13_c01.jpg scan_box=496,453,587,517 size=700x492 on=M01
2026-12-02 15:58:22 UTC  CROP  P19 P19_c01.jpg scan_box=164,352,268,433 size=700x545 on=M01
2026-12-02 15:58:22 UTC  CROP  P22 P22_c01.jpg scan_box=1466,70,1556,156 size=700x669
2026-12-02 15:58:22 UTC  CROP  P25 P25_c01.jpg scan_box=749,500,1426,622 size=700x126
2026-12-02 15:58:22 UTC  CROP  P26 P26_c01.jpg scan_box=816,680,969,769 size=700x407
2026-12-02 15:58:23 UTC  CROP  P27 P27_c01.jpg scan_box=226,817,357,921 size=700x556
2026-12-02 15:58:23 UTC  CROP  P28 P28_c01.jpg scan_box=352,765,909,889 size=700x156
2026-12-02 15:58:23 UTC  CROP  P29 P29_c01.jpg scan_box=894,762,1149,864 size=700x280
2026-12-02 15:58:23 UTC  CROP  P30 P30_c01.jpg scan_box=1246,741,1529,839 size=700x242
2026-12-02 15:58:23 UTC  CROP  P31 P31_c01.jpg scan_box=579,882,694,981 size=700x603
2026-12-02 15:58:24 UTC  CROP  P32 P32_c01.jpg scan_box=759,870,861,956 size=700x590
2026-12-02 15:58:24 UTC  CROP  P33 P33_c01.jpg scan_box=1027,831,1158,937 size=700x566
2026-12-02 15:58:24 UTC  CROP  P42 P42_c01.jpg scan_box=642,1906,943,2106 size=700x465
2026-12-02 15:58:24 UTC  CROP  P42 P42_c02.jpg scan_box=992,1938,1384,2090 size=700x271
2026-12-02 15:58:24 UTC  CROP  P44 P44_c01.jpg scan_box=863,2144,971,2239 size=700x616
2026-12-02 15:58:24 UTC  CROP  P51 P51_c01.jpg scan_box=3,2088,415,2348 size=700x442 on=page.jpg
2026-12-02 15:59:31 UTC  CROP  X01 X01_c01.jpg scan_box=305,323,382,396 size=700x664 on=M01
2026-12-02 16:00:11 UTC  READINGS  places=19 letters=30 seen_sha256=f81a483f4db59c3d9d85f32b5dd0e5e0cf57e9c314e9e2dff9418986fb35926a
2026-12-02 16:01:50 UTC  CROP  P25 P25_c02.jpg scan_box=821,513,1084,606 size=700x248
2026-12-02 16:01:51 UTC  CROP  P42 P42_c03.jpg scan_box=448,1988,623,2093 size=700x420
2026-12-02 16:04:36 UTC  APPLY  places=19 changed=7 page_sha256=1963209abd556ae787a676937cff27b62faf6b14c8df156274bd95c8128c1877 answers_sha256=ef01fe3d747e398cb221a978ad77d04c6eb257d138f5aecb69942e1a47896e9f unknown_commands=0
2026-12-02 16:04:36 UTC  DONE  all conditions hold
```
