# How the run worked: Q156x6_03_156-6_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_03_156-6_044

Page: cote 156-6, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 11:49:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 3 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:11 UTC  PLACES  places=19 pictures=6 his=4 placed_by_map=27
2026-12-03 11:44:15 UTC  CROP  P03 P03_c01.jpg scan_box=1257,48,1474,127 size=700x255
2026-12-03 11:44:15 UTC  CROP  P05 P05_c01.jpg scan_box=279,223,839,305 size=700x102
2026-12-03 11:44:15 UTC  CROP  P06 P06_c01.jpg scan_box=834,278,1183,351 size=700x146
2026-12-03 11:44:15 UTC  CROP  P08 P08_c01.jpg scan_box=493,635,782,721 size=700x208
2026-12-03 11:44:15 UTC  CROP  P09 P09_c01.jpg scan_box=815,622,1087,709 size=700x224
2026-12-03 11:44:16 UTC  CROP  P10 P10_c01.jpg scan_box=1198,1110,1422,1187 size=700x241
2026-12-03 11:44:16 UTC  CROP  P11 P11_c01.jpg scan_box=1429,1095,1582,1186 size=700x416
2026-12-03 11:44:16 UTC  CROP  P12 P12_c01.jpg scan_box=788,1194,1382,1323 size=700x152
2026-12-03 11:44:16 UTC  CROP  P14 P14_c01.jpg scan_box=803,1467,1057,1518 size=700x141
2026-12-03 11:44:16 UTC  CROP  P15 P15_c01.jpg scan_box=875,1519,1423,1610 size=700x116
2026-12-03 11:44:16 UTC  CROP  P17 P17_c01.jpg scan_box=1307,1684,1517,1766 size=700x273
2026-12-03 11:44:17 UTC  CROP  P19 P19_c01.jpg scan_box=614,1780,835,1877 size=700x307
2026-12-03 11:44:17 UTC  CROP  P22 P22_c01.jpg scan_box=1480,1866,1667,1926 size=700x225
2026-12-03 11:44:17 UTC  CROP  P24 P24_c01.jpg scan_box=1391,2090,1651,2173 size=700x223
2026-12-03 11:44:17 UTC  CROP  P27 P27_c01.jpg scan_box=910,2261,1101,2329 size=700x249
2026-12-03 11:45:35 UTC  READINGS  places=19 letters=37 seen_sha256=33b4d7bd3ee41d2dae10b2684c8b53251dcb5397cbb8eb037d1cfaaec937116f
2026-12-03 11:46:53 UTC  CROP  P08 P08_c02.jpg scan_box=906,554,1015,609 size=700x353
2026-12-03 11:46:53 UTC  CROP  X01 X01_c01.jpg scan_box=910,1025,1007,1095 size=700x505 on=G04
2026-12-03 11:49:11 UTC  APPLY  places=19 changed=8 page_sha256=102f86e9f5a158da3ab7527f81b01256a5c9baf91b8c24c3a51802dcd463ce99 answers_sha256=8520db3d4887446076bd2509cc6fcf870f92982d8922c0b6c4ca697bf6d8b710 unknown_commands=0
2026-12-03 11:49:11 UTC  DONE  all conditions hold
```
