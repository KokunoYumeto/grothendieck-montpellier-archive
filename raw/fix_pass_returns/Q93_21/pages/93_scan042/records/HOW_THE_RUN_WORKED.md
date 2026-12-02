# How the run worked: Q93_21_93_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_21_93_042

Page: cote 93, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:29:26 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=21
2026-12-02 13:31:41 UTC  CROP  P01 P01_c01.jpg scan_box=587,118,752,184 size=700x280
2026-12-02 13:31:41 UTC  CROP  P03 P03_c01.jpg scan_box=827,190,1085,251 size=700x166
2026-12-02 13:31:41 UTC  CROP  P05 P05_c01.jpg scan_box=525,398,1086,469 size=700x89
2026-12-02 13:31:42 UTC  CROP  P06 P06_c01.jpg scan_box=259,527,637,600 size=700x135
2026-12-02 13:31:42 UTC  CROP  P07 P07_c01.jpg scan_box=845,614,1104,678 size=700x173
2026-12-02 13:31:42 UTC  CROP  P09 P09_c01.jpg scan_box=251,690,508,747 size=700x155
2026-12-02 13:31:42 UTC  CROP  P10 P10_c01.jpg scan_box=413,747,859,812 size=700x102
2026-12-02 13:31:42 UTC  CROP  P11 P11_c01.jpg scan_box=1412,858,1487,923 size=700x607
2026-12-02 13:31:42 UTC  CROP  P13 P13_c01.jpg scan_box=1476,1003,1635,1077 size=700x326
2026-12-02 13:31:42 UTC  CROP  P13 P13_c02.jpg scan_box=256,1068,626,1144 size=700x144
2026-12-02 13:31:43 UTC  CROP  P17 P17_c01.jpg scan_box=1078,1424,1220,1486 size=700x306
2026-12-02 13:31:43 UTC  CROP  P18 P18_c01.jpg scan_box=940,1628,1112,1696 size=700x277
2026-12-02 13:31:43 UTC  CROP  P18 P18_c02.jpg scan_box=1386,1745,1710,1840 size=700x205
2026-12-02 13:31:43 UTC  CROP  P19 P19_c01.jpg scan_box=1165,1893,1715,1958 size=700x83
2026-12-02 13:31:43 UTC  CROP  P19 P19_c02.jpg scan_box=529,1944,1143,2005 size=700x70
2026-12-02 13:31:43 UTC  CROP  P19 P19_c03.jpg scan_box=1124,1947,1715,2005 size=700x69
2026-12-02 13:31:43 UTC  CROP  P20 P20_c01.jpg scan_box=241,1951,498,2029 size=700x212
2026-12-02 13:31:44 UTC  CROP  P21 P21_c01.jpg scan_box=492,1979,653,2034 size=700x239
2026-12-02 13:33:18 UTC  CROP  P25 P25_c01.jpg scan_box=27,1411,433,2065 size=435x700 on=page.jpg
2026-12-02 13:34:17 UTC  READINGS  places=15 letters=30 seen_sha256=b97d7b927d43b73f6bfbff80fe77ae1b387beca8c887293af6bb473e1147e433
2026-12-02 13:40:19 UTC  APPLY  places=15 changed=7 page_sha256=c9b26976a5722e7ac4064c7a54c5886575da7bb94d345833d5ab7f3a3ef6cc94 answers_sha256=c7e50c00a9ff681f0ba12f32a5909ee4daf365560d4958e63fd6051d8628f373 unknown_commands=0
2026-12-02 13:40:19 UTC  DONE  all conditions hold
2026-12-02 14:19:20 UTC  DONE  all conditions hold
```
