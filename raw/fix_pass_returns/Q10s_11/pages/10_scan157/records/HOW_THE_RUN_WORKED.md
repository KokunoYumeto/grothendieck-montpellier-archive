# How the run worked: Q10s_11_10_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_11_10_157

Page: cote 10, scan 157. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 12 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:49 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=32
2026-12-02 15:55:27 UTC  CROP  P01 P01_c01.jpg scan_box=712,58,918,136 size=700x265
2026-12-02 15:55:27 UTC  CROP  P02 P02_c01.jpg scan_box=371,134,726,223 size=700x175
2026-12-02 15:55:27 UTC  CROP  P03 P03_c01.jpg scan_box=1461,201,1688,313 size=700x345
2026-12-02 15:55:27 UTC  CROP  P04 P04_c01.jpg scan_box=1082,348,1291,435 size=700x291
2026-12-02 15:55:27 UTC  CROP  P05 P05_c01.jpg scan_box=1310,334,1663,429 size=700x188
2026-12-02 15:55:27 UTC  CROP  P07 P07_c01.jpg scan_box=711,479,786,560 size=648x700
2026-12-02 15:55:28 UTC  CROP  P08 P08_c01.jpg scan_box=783,564,1043,653 size=700x240
2026-12-02 15:55:28 UTC  CROP  P09 P09_c01.jpg scan_box=1175,563,1403,635 size=700x221
2026-12-02 15:55:28 UTC  CROP  P11 P11_c01.jpg scan_box=1104,642,1476,721 size=700x149
2026-12-02 15:55:28 UTC  CROP  P12 P12_c01.jpg scan_box=865,722,988,783 size=700x347
2026-12-02 15:55:28 UTC  CROP  P13 P13_c01.jpg scan_box=308,813,472,899 size=700x367
2026-12-02 15:55:28 UTC  CROP  P15 P15_c01.jpg scan_box=1029,795,1304,882 size=700x221
2026-12-02 15:55:28 UTC  CROP  P16 P16_c01.jpg scan_box=527,942,1027,1038 size=700x134
2026-12-02 15:55:29 UTC  CROP  P16 P16_c02.jpg scan_box=1499,866,1681,955 size=700x342
2026-12-02 15:55:29 UTC  CROP  P20 P20_c01.jpg scan_box=967,1020,1407,1097 size=700x122
2026-12-02 15:55:29 UTC  CROP  P22 P22_c01.jpg scan_box=557,1230,669,1280 size=700x312
2026-12-02 15:55:29 UTC  CROP  X01 X01_c01.jpg scan_box=924,1313,1049,1388 size=700x420 on=G04
2026-12-02 15:55:29 UTC  CROP  P24 P24_c01.jpg scan_box=737,1489,946,1564 size=700x251
2026-12-02 15:55:29 UTC  CROP  P28 P28_c01.jpg scan_box=1182,1732,1653,1820 size=700x131
2026-12-02 15:55:30 UTC  CROP  P29 P29_c01.jpg scan_box=551,1788,922,1893 size=700x198
2026-12-02 15:55:30 UTC  CROP  P30 P30_c01.jpg scan_box=955,1813,1048,1896 size=700x625
2026-12-02 15:55:30 UTC  CROP  P31 P31_c01.jpg scan_box=1112,1883,1413,1971 size=700x205
2026-12-02 15:55:30 UTC  CROP  P33 P33_c01.jpg scan_box=19,145,436,543 size=700x668 on=page.jpg
2026-12-02 15:55:30 UTC  CROP  P36 P36_c01.jpg scan_box=11,1612,164,1716 size=700x476 on=page.jpg
2026-12-02 15:55:30 UTC  CROP  P37 P37_c01.jpg scan_box=26,2040,199,2144 size=700x421 on=page.jpg
2026-12-02 15:59:15 UTC  READINGS  places=23 letters=26 seen_sha256=11be3eb855806f8c613e3804f69ee08a71ca3f4b09d528510ee9edbb45b9740f
2026-12-02 16:03:20 UTC  APPLY  places=23 changed=20 page_sha256=caddf6dab9e628046a1e3bc3230eec0e2be6fb09df35c287bd63afea5e70cc4b answers_sha256=73305f6f76a4f1396f9dbcec4e7943e00a0ba84e5b9298ad848552c1a56b32f3 unknown_commands=0
2026-12-02 16:03:20 UTC  DONE  all conditions hold
```
