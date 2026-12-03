# How the run worked: Q64_26_64_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_26_64_088

Page: cote 64, scan 88. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:36 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=15
2026-12-03 15:22:36 UTC  CROP  P02 P02_c01.jpg scan_box=638,303,1041,410 size=700x186
2026-12-03 15:22:37 UTC  CROP  P04 P04_c01.jpg scan_box=1276,444,1422,519 size=700x360
2026-12-03 15:22:37 UTC  CROP  P05 P05_c01.jpg scan_box=584,505,1019,645 size=700x225
2026-12-03 15:22:38 UTC  CROP  P06 P06_c01.jpg scan_box=560,711,745,843 size=700x499
2026-12-03 15:22:39 UTC  CROP  P06 P06_c02.jpg scan_box=848,668,1553,842 size=700x173
2026-12-03 15:22:40 UTC  CROP  P09 P09_c01.jpg scan_box=595,1703,777,1799 size=700x369
2026-12-03 15:22:40 UTC  CROP  P09 P09_c02.jpg scan_box=884,1695,1266,1827 size=700x242
2026-12-03 15:22:41 UTC  CROP  P10 P10_c01.jpg scan_box=256,1932,354,2054 size=562x700
2026-12-03 15:22:42 UTC  CROP  P11 P11_c01.jpg scan_box=483,1909,642,1983 size=700x326
2026-12-03 15:22:42 UTC  CROP  P12 P12_c01.jpg scan_box=963,1870,1067,1975 size=693x700
2026-12-03 15:22:43 UTC  CROP  P13 P13_c01.jpg scan_box=670,1997,882,2076 size=700x261
2026-12-03 15:22:44 UTC  CROP  P14 P14_c01.jpg scan_box=1017,1957,1287,2100 size=700x371
2026-12-03 15:22:45 UTC  CROP  P15 P15_c01.jpg scan_box=555,2095,913,2215 size=700x235
2026-12-03 15:22:46 UTC  CROP  P15 P15_c02.jpg scan_box=879,2075,1245,2221 size=700x279
2026-12-03 15:22:46 UTC  CROP  P15 P15_c03.jpg scan_box=1279,2049,1665,2207 size=700x287
2026-12-03 15:23:51 UTC  CROP  P06 P06_c03.jpg scan_box=1223,670,1326,782 size=644x700
2026-12-03 15:24:17 UTC  READINGS  places=11 letters=18 seen_sha256=82b82f818e156dd2cb6c835c56e2c13958bd90a97cd7fcbeb5019549ff4c097d
2026-12-03 15:25:06 UTC  CROP  X01 X01_c01.jpg scan_box=438,1163,586,1265 size=700x482 on=G02
2026-12-03 15:26:18 UTC  APPLY  places=11 changed=10 page_sha256=689b97607e4faeff0cbcbeda55b73397b86d1f77c563b533464759414be527f4 answers_sha256=84b0c094330793ba6de0a9dc31d9747794f0021e0db62289fbec53f0a80d5359 unknown_commands=0
2026-12-03 15:26:19 UTC  DONE  all conditions hold
```
