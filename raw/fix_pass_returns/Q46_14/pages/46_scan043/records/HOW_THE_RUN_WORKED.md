# How the run worked: Q46_14_46_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_14_46_043

Page: cote 46, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:10 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=16
2026-12-03 20:43:18 UTC  CROP  P01 P01_c01.jpg scan_box=1168,73,1330,151 size=700x337
2026-12-03 20:43:18 UTC  CROP  P02 P02_c01.jpg scan_box=286,116,992,218 size=700x101
2026-12-03 20:43:18 UTC  CROP  P03 P03_c01.jpg scan_box=197,265,508,377 size=700x252
2026-12-03 20:43:18 UTC  CROP  P04 P04_c01.jpg scan_box=1034,243,1441,360 size=700x201
2026-12-03 20:43:18 UTC  CROP  P05 P05_c01.jpg scan_box=837,509,1024,613 size=700x389
2026-12-03 20:43:18 UTC  CROP  P09 P09_c01.jpg scan_box=1302,769,1582,860 size=700x228
2026-12-03 20:43:18 UTC  CROP  P10 P10_c01.jpg scan_box=595,1049,1051,1170 size=700x186
2026-12-03 20:43:18 UTC  CROP  P11 P11_c01.jpg scan_box=585,1227,1030,1368 size=700x222
2026-12-03 20:43:18 UTC  CROP  P11 P11_c02.jpg scan_box=1019,1189,1635,1310 size=700x138
2026-12-03 20:43:19 UTC  CROP  P14 P14_c01.jpg scan_box=1465,1279,1612,1375 size=700x457
2026-12-03 20:43:19 UTC  CROP  P16 P16_c01.jpg scan_box=433,1629,1015,1795 size=700x200
2026-12-03 20:43:19 UTC  CROP  P17 P17_c01.jpg scan_box=1302,1621,1506,1712 size=700x312
2026-12-03 20:43:28 UTC  CROP  P09 P09_c02.jpg scan_box=951,778,1287,900 size=700x254
2026-12-03 20:43:28 UTC  CROP  P18 P18_c01.jpg scan_box=368,11,882,99 size=700x120
2026-12-03 20:43:28 UTC  CROP  P20 P20_c01.jpg scan_box=15,486,201,787 size=433x700
2026-12-03 20:43:28 UTC  CROP  P21 P21_c01.jpg scan_box=193,1852,1003,2027 size=700x151
2026-12-03 20:43:42 UTC  READINGS  places=13 letters=24 seen_sha256=b518a25752137faeb5b84865f9c5f075dc96f3a2bf6511f938e47436e68df8f9
2026-12-03 20:44:14 UTC  APPLY  places=13 changed=5 page_sha256=a4705fb3fdab0d4c9be208e3df1100c67b97fceca34d2b6b3b559b9fab00749f answers_sha256=a3fc4d68f3980a5802c93d573a9a0b9b6d9aedac898a2ee854e0e056ae481cd5 unknown_commands=0
2026-12-03 20:44:14 UTC  DONE  all conditions hold
2026-12-03 20:48:09 UTC  DONE  all conditions hold
```
