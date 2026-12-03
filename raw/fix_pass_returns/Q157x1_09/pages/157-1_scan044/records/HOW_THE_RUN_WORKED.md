# How the run worked: Q157x1_09_157-1_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_09_157-1_044

Page: cote 157-1, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 20:35:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:22:18 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-03 20:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=734,18,945,84 size=700x219
2026-12-03 20:23:20 UTC  CROP  P02 P02_c01.jpg scan_box=780,70,1301,150 size=700x107
2026-12-03 20:23:20 UTC  CROP  P06 P06_c01.jpg scan_box=363,755,818,852 size=700x149
2026-12-03 20:23:20 UTC  CROP  P06 P06_c02.jpg scan_box=754,734,1221,883 size=700x223
2026-12-03 20:23:21 UTC  CROP  P07 P07_c01.jpg scan_box=1339,727,1436,827 size=679x700
2026-12-03 20:23:21 UTC  CROP  P09 P09_c01.jpg scan_box=1253,827,1597,898 size=700x144
2026-12-03 20:23:22 UTC  CROP  P10 P10_c01.jpg scan_box=186,1093,546,1199 size=700x206
2026-12-03 20:23:22 UTC  CROP  P11 P11_c01.jpg scan_box=331,1019,788,1103 size=700x129
2026-12-03 20:23:22 UTC  CROP  P12 P12_c01.jpg scan_box=251,1161,908,1565 size=700x430
2026-12-03 20:23:23 UTC  CROP  P13 P13_c01.jpg scan_box=947,1490,1036,1584 size=663x700 on=G05
2026-12-03 20:23:23 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1913,1389,1999 size=700x156
2026-12-03 20:23:24 UTC  CROP  P22 P22_c01.jpg scan_box=11,1141,224,1473 size=449x700 on=page.jpg
2026-12-03 20:23:24 UTC  CROP  P22 P22_c02.jpg scan_box=19,1413,292,1712 size=639x700 on=page.jpg
2026-12-03 20:24:44 UTC  READINGS  places=11 letters=11 seen_sha256=82912ae08a21752745f2c86b353624985126b7f6fbb6fcf9405b78884184bf83
2026-12-03 20:26:36 UTC  CROP  X01 X01_c01.jpg scan_box=287,2029,396,2109 size=700x514 on=G05
2026-12-03 20:27:23 UTC  APPLY  places=11 changed=10 page_sha256=034f6fc547aeea02aa956e918a7911d4a95cefbd245688dd4ea6eb7b0faafd5a answers_sha256=7864ef22f737f46c1ca5ec323afcbea7c6cbf078e1d01f3d31c2837b149502ee unknown_commands=0
2026-12-03 20:27:23 UTC  DONE  all conditions hold
2026-12-03 20:34:19 UTC  APPLY  places=11 changed=10 page_sha256=034f6fc547aeea02aa956e918a7911d4a95cefbd245688dd4ea6eb7b0faafd5a answers_sha256=97f0469dabc99adf92d97c9c493d70080ec8eff6f0820ff0ab93f08672e562e9 unknown_commands=0
2026-12-03 20:34:19 UTC  DONE  all conditions hold
2026-12-03 20:35:21 UTC  DONE  all conditions hold
```
