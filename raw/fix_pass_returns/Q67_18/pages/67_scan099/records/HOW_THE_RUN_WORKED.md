# How the run worked: Q67_18_67_099

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_18_67_099

Page: cote 67, scan 99. Written by tools/done.py from out/progress.log, 2026-12-03 08:53:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:32:58 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-03 08:41:32 UTC  CROP  P02 P02_c01.jpg scan_box=1058,211,1421,304 size=700x179
2026-12-03 08:41:32 UTC  CROP  P02 P02_c02.jpg scan_box=1740,223,1973,315 size=700x276
2026-12-03 08:41:32 UTC  CROP  P03 P03_c01.jpg scan_box=398,319,527,394 size=700x407
2026-12-03 08:41:32 UTC  CROP  P04 P04_c01.jpg scan_box=429,370,683,482 size=700x309
2026-12-03 08:41:32 UTC  CROP  P07 P07_c01.jpg scan_box=732,720,1254,832 size=700x150
2026-12-03 08:41:33 UTC  CROP  P08 P08_c01.jpg scan_box=1388,834,1623,954 size=700x357
2026-12-03 08:41:33 UTC  CROP  P09 P09_c01.jpg scan_box=568,934,881,1030 size=700x215
2026-12-03 08:41:33 UTC  CROP  P10 P10_c01.jpg scan_box=391,998,789,1116 size=700x208
2026-12-03 08:41:33 UTC  CROP  P11 P11_c01.jpg scan_box=546,1120,809,1284 size=700x437
2026-12-03 08:41:33 UTC  CROP  P12 P12_c01.jpg scan_box=811,1282,1161,1378 size=700x192
2026-12-03 08:41:33 UTC  CROP  P13 P13_c01.jpg scan_box=542,1759,932,1867 size=700x194
2026-12-03 08:41:33 UTC  CROP  P16 P16_c01.jpg scan_box=1240,1889,1539,1988 size=700x232
2026-12-03 08:41:34 UTC  CROP  P19 P19_c01.jpg scan_box=1725,2353,1920,2472 size=700x427
2026-12-03 08:41:34 UTC  CROP  P20 P20_c01.jpg scan_box=1947,2363,2109,2459 size=700x415
2026-12-03 08:41:34 UTC  CROP  P21 P21_c01.jpg scan_box=748,2484,1038,2594 size=700x266
2026-12-03 08:41:34 UTC  CROP  P22 P22_c01.jpg scan_box=1235,2474,1651,2592 size=700x199
2026-12-03 08:41:34 UTC  CROP  P23 P23_c01.jpg scan_box=1295,2579,1450,2676 size=700x438
2026-12-03 08:41:34 UTC  CROP  P24 P24_c01.jpg scan_box=36,2558,259,2942 size=407x700
2026-12-03 08:43:17 UTC  READINGS  places=17 letters=33 seen_sha256=9d5e2831663d866191bf3ea2b1eef67967475fd799322bbabe185de293b1669d
2026-12-03 08:51:32 UTC  CROP  P11 P11_c02.jpg scan_box=937,1117,1077,1219 size=700x510
2026-12-03 08:51:33 UTC  CROP  X01 X01_c01.jpg scan_box=1114,1892,1225,1988 size=700x605 on=G03
2026-12-03 08:51:33 UTC  CROP  X02 X02_c01.jpg scan_box=840,1999,1127,2096 size=700x237 on=G03
2026-12-03 08:51:33 UTC  CROP  X03 X03_c01.jpg scan_box=1114,2289,1311,2387 size=700x348 on=G04
2026-12-03 08:53:32 UTC  APPLY  places=17 changed=8 page_sha256=84a111bf34cd3eb5d79130a73d3048e0d25cde9c0f298bae7a07419d87d55660 answers_sha256=cd9d10f7e536de64be210e513e3488fd581ccb55f5f08673d1a87447d92f75b1 unknown_commands=0
2026-12-03 08:53:32 UTC  DONE  all conditions hold
```
