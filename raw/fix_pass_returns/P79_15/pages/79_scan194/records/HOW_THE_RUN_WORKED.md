# How the run worked: P79_15_79_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_15_79_194

Page: cote 79, scan 194. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:39:02 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-01 18:39:44 UTC  CROP  P03 P03_c01.jpg scan_box=629,258,1134,335 size=700x107
2026-12-01 18:39:44 UTC  CROP  P04 P04_c01.jpg scan_box=610,465,898,547 size=700x199
2026-12-01 18:39:45 UTC  CROP  P04 P04_c02.jpg scan_box=1163,524,1299,613 size=700x458
2026-12-01 18:39:45 UTC  CROP  P04 P04_c03.jpg scan_box=1239,638,1455,717 size=700x256
2026-12-01 18:39:46 UTC  CROP  P06 P06_c01.jpg scan_box=910,850,1187,953 size=700x260
2026-12-01 18:39:46 UTC  CROP  P07 P07_c01.jpg scan_box=511,1043,1060,1188 size=700x185
2026-12-01 18:39:46 UTC  CROP  P07 P07_c02.jpg scan_box=610,1164,1051,1273 size=700x173
2026-12-01 18:39:47 UTC  CROP  P07 P07_c03.jpg scan_box=1145,1160,1346,1313 size=700x533
2026-12-01 18:39:47 UTC  CROP  P09 P09_c01.jpg scan_box=601,1500,892,1599 size=700x238
2026-12-01 18:39:48 UTC  CROP  P11 P11_c01.jpg scan_box=444,1606,526,1711 size=547x700
2026-12-01 18:39:48 UTC  CROP  P14 P14_c01.jpg scan_box=564,1792,1031,1917 size=700x187
2026-12-01 18:39:49 UTC  CROP  P14 P14_c02.jpg scan_box=1051,1766,1375,1875 size=700x235
2026-12-01 18:39:50 UTC  CROP  P15 P15_c01.jpg scan_box=609,1966,1208,2077 size=700x130
2026-12-01 18:39:50 UTC  CROP  P20 P20_c01.jpg scan_box=1141,2096,1588,2213 size=700x183
2026-12-01 18:39:51 UTC  CROP  P21 P21_c01.jpg scan_box=27,874,364,1234 size=655x700
2026-12-01 18:39:51 UTC  CROP  P21 P21_c02.jpg scan_box=220,697,490,962 size=700x687
2026-12-01 18:39:51 UTC  CROP  P22 P22_c01.jpg scan_box=23,1237,498,1507 size=700x398
2026-12-01 18:39:52 UTC  CROP  P23 P23_c01.jpg scan_box=34,1787,421,2135 size=700x629 on=G04
2026-12-01 18:40:54 UTC  READINGS  places=16 letters=31 seen_sha256=b28742a537c9b2b1716e6c69c9fd523f79d228cd487767a6adb65a257818e289
2026-12-01 18:42:04 UTC  CROP  P04 P04_c04.jpg scan_box=632,615,888,715 size=700x273
2026-12-01 18:42:05 UTC  CROP  P22 P22_c02.jpg scan_box=332,1094,427,1165 size=700x523
2026-12-01 18:43:29 UTC  READINGS  places=16 letters=31 seen_sha256=ee187228ea3da69b9524a0c7b912f8e6e05850e8fb58ed4d6b282c34291f247c
2026-12-01 18:43:30 UTC  APPLY  places=16 changed=8 page_sha256=99cb9ca21e2811d7f9b32af7e78e528f4f1ac4f86363a2571e7f0203f3024aa5 answers_sha256=e1a66836f7bde4f497ef74dcb2a72356fa3b38eafacc7817368f3876f4d6d018 unknown_commands=0
2026-12-01 18:43:30 UTC  DONE  all conditions hold
```
