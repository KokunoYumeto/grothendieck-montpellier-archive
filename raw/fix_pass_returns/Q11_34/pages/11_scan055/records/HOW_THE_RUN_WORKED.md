# How the run worked: Q11_34_11_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_34_11_055

Page: cote 11, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 19:47:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:08 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=18
2026-12-02 19:34:34 UTC  CROP  P01 P01_c01.jpg scan_box=396,247,497,327 size=700x554
2026-12-02 19:34:35 UTC  CROP  P02 P02_c01.jpg scan_box=428,344,640,403 size=700x195
2026-12-02 19:34:36 UTC  CROP  P04 P04_c01.jpg scan_box=1112,513,1336,592 size=700x247
2026-12-02 19:34:37 UTC  CROP  P04 P04_c02.jpg scan_box=1145,566,1558,639 size=700x124
2026-12-02 19:34:38 UTC  CROP  P05 P05_c01.jpg scan_box=243,816,484,895 size=700x229
2026-12-02 19:34:38 UTC  CROP  P06 P06_c01.jpg scan_box=234,989,316,1075 size=667x700
2026-12-02 19:34:39 UTC  CROP  P08 P08_c01.jpg scan_box=704,1047,866,1171 size=700x536
2026-12-02 19:34:40 UTC  CROP  P09 P09_c01.jpg scan_box=142,1216,489,1328 size=700x226
2026-12-02 19:34:41 UTC  CROP  P10 P10_c01.jpg scan_box=1005,1343,1247,1481 size=700x399
2026-12-02 19:34:42 UTC  CROP  P12 P12_c01.jpg scan_box=1205,1629,1424,1755 size=700x403
2026-12-02 19:34:43 UTC  CROP  P12 P12_c02.jpg scan_box=1512,1620,1695,1744 size=700x474
2026-12-02 19:34:44 UTC  CROP  P17 P17_c01.jpg scan_box=512,1976,811,2050 size=700x173
2026-12-02 19:36:53 UTC  READINGS  places=10 letters=19 seen_sha256=9b7f944b8b9ad2fed8741ba0ddad91c45eafd0c99f63f82b2a5cabbcd1d40f94
2026-12-02 19:38:52 UTC  CROP  P04 P04_c03.jpg scan_box=695,545,1083,620 size=700x135
2026-12-02 19:38:53 UTC  CROP  P08 P08_c02.jpg scan_box=504,1089,654,1156 size=700x313
2026-12-02 19:38:54 UTC  CROP  P12 P12_c03.jpg scan_box=208,1568,307,1816 size=279x700 on=page.jpg
2026-12-02 19:38:55 UTC  CROP  X01 X01_c01.jpg scan_box=1322,1197,1726,1273 size=700x132 on=G04
2026-12-02 19:42:54 UTC  CROP  X02 X02_c01.jpg scan_box=464,1340,611,1432 size=700x438 on=G04
2026-12-02 19:45:22 UTC  CROP  X03 X03_c01.jpg scan_box=911,1899,1089,1963 size=700x252 on=G06
2026-12-02 19:47:56 UTC  APPLY  places=10 changed=8 page_sha256=11d337c096635072d2f1107eee2bee3f44bbe93ee77fb0ec3d0dbd856314a64b answers_sha256=e127fcd42c15d1bfa6f9c6be031c59f4125155fa9e323ab71babee9543eb7323 unknown_commands=0
2026-12-02 19:47:58 UTC  DONE  all conditions hold
```
