# How the run worked: Q157x5_04_157-5_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_04_157-5_022

Page: cote 157-5, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:31 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=31
2026-12-03 15:36:55 UTC  CROP  P02 P02_c01.jpg scan_box=1211,95,1460,156 size=700x171
2026-12-03 15:36:56 UTC  CROP  P06 P06_c01.jpg scan_box=1201,211,1418,306 size=700x306
2026-12-03 15:36:57 UTC  CROP  P15 P15_c01.jpg scan_box=308,921,614,1001 size=700x183
2026-12-03 15:36:57 UTC  CROP  P16 P16_c01.jpg scan_box=1102,891,1200,965 size=700x529
2026-12-03 15:36:58 UTC  CROP  P17 P17_c01.jpg scan_box=305,1035,446,1094 size=700x293
2026-12-03 15:36:59 UTC  CROP  P18 P18_c01.jpg scan_box=1032,980,1138,1055 size=700x495
2026-12-03 15:36:59 UTC  CROP  P20 P20_c01.jpg scan_box=1322,1044,1540,1121 size=700x247
2026-12-03 15:37:00 UTC  CROP  P21 P21_c01.jpg scan_box=498,1253,807,1366 size=700x256
2026-12-03 15:37:00 UTC  CROP  P21 P21_c02.jpg scan_box=1003,1374,1422,1488 size=700x190
2026-12-03 15:37:00 UTC  CROP  P22 P22_c01.jpg scan_box=1262,1433,1433,1508 size=700x307
2026-12-03 15:37:01 UTC  CROP  P23 P23_c01.jpg scan_box=726,1667,918,1747 size=700x292
2026-12-03 15:37:01 UTC  CROP  P24 P24_c01.jpg scan_box=1066,1676,1478,1781 size=700x178
2026-12-03 15:37:02 UTC  CROP  P27 P27_c01.jpg scan_box=787,1800,1223,1889 size=700x143
2026-12-03 15:37:02 UTC  CROP  P28 P28_c01.jpg scan_box=306,1946,713,2051 size=700x181
2026-12-03 15:37:03 UTC  CROP  P28 P28_c02.jpg scan_box=697,1892,1270,2016 size=700x151
2026-12-03 15:37:04 UTC  CROP  P29 P29_c01.jpg scan_box=314,2015,821,2130 size=700x159
2026-12-03 15:37:05 UTC  CROP  P30 P30_c01.jpg scan_box=634,2096,860,2195 size=700x307
2026-12-03 15:37:05 UTC  CROP  P31 P31_c01.jpg scan_box=787,2175,1287,2261 size=700x120
2026-12-03 15:39:07 UTC  READINGS  places=16 letters=16 seen_sha256=ac40dcea296ad6006e476498d8d2cb93fe6b81a1ddd02751b49e2e931f4f0d01
2026-12-03 15:42:38 UTC  CROP-REFUSED  P29 used=18 cap=18
2026-12-03 15:43:57 UTC  APPLY  places=16 changed=13 page_sha256=0d89453a72abfd825cb7fc0f6e3fd8b2fe494993deae4a217df3bfdaae38998d answers_sha256=566f000f09f5f94a35acc4ba64c64c9d1f5f900543df31c914249c02d9178fb2 unknown_commands=0
2026-12-03 15:43:57 UTC  DONE  all conditions hold
2026-12-03 16:03:17 UTC  DONE  all conditions hold
```
