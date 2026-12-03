# How the run worked: Q157x2_50_157-2_250

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_50_157-2_250

Page: cote 157-2, scan 250. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:32 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=27
2026-12-03 15:41:32 UTC  CROP  P02 P02_c01.jpg scan_box=1181,224,1410,336 size=700x342
2026-12-03 15:41:32 UTC  CROP  P06 P06_c01.jpg scan_box=1040,648,1277,747 size=700x292
2026-12-03 15:41:33 UTC  CROP  P11 P11_c01.jpg scan_box=674,1316,853,1410 size=700x368
2026-12-03 15:41:33 UTC  CROP  P14 P14_c01.jpg scan_box=813,1358,1180,1457 size=700x189
2026-12-03 15:41:33 UTC  CROP  P18 P18_c01.jpg scan_box=1505,1616,1650,1705 size=700x430
2026-12-03 15:41:33 UTC  CROP  P19 P19_c01.jpg scan_box=1127,1625,1499,1728 size=700x194
2026-12-03 15:41:34 UTC  CROP  P21 P21_c01.jpg scan_box=1214,1831,1424,1933 size=700x340
2026-12-03 15:41:34 UTC  CROP  P22 P22_c01.jpg scan_box=650,1951,916,2071 size=700x316
2026-12-03 15:41:34 UTC  CROP  P22 P22_c02.jpg scan_box=988,1925,1259,2023 size=700x253
2026-12-03 15:41:35 UTC  CROP  P23 P23_c01.jpg scan_box=1241,1975,1433,2068 size=700x339
2026-12-03 15:41:35 UTC  CROP  P24 P24_c01.jpg scan_box=265,2097,527,2200 size=700x275
2026-12-03 15:41:35 UTC  CROP  P25 P25_c01.jpg scan_box=504,2024,1034,2163 size=700x184
2026-12-03 15:41:35 UTC  CROP  P26 P26_c01.jpg scan_box=274,2156,675,2250 size=700x164
2026-12-03 15:41:36 UTC  CROP  P27 P27_c01.jpg scan_box=666,2258,758,2338 size=700x609
2026-12-03 15:42:57 UTC  CROP  P18 P18_c02.jpg scan_box=1503,1556,1650,1631 size=700x357
2026-12-03 15:43:21 UTC  READINGS  places=13 letters=13 seen_sha256=7713ef98d29b8578fc0508ff895e650d7d725f6c37d0aafa47a27438ccd7e541
2026-12-03 15:44:48 UTC  CROP  X01 X01_c01.jpg scan_box=1413,1221,1519,1337 size=640x700 on=G04
2026-12-03 15:45:58 UTC  CROP  X02 X02_c01.jpg scan_box=269,1556,696,1671 size=700x189 on=G04
2026-12-03 15:47:28 UTC  APPLY  places=13 changed=11 page_sha256=513d959bcaef89d8df6c8d75918100a97ed76d898ef51eaa9e54a4bcb063edcd answers_sha256=666251217f6537641b016d1d957a0b320ddaeb4d5622f31cfa04eee789a49157 unknown_commands=0
2026-12-03 15:47:29 UTC  DONE  all conditions hold
```
