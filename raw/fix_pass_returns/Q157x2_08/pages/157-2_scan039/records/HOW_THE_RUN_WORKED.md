# How the run worked: Q157x2_08_157-2_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_08_157-2_039

Page: cote 157-2, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:47 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=20
2026-12-03 15:47:49 UTC  CROP  P01 P01_c01.jpg scan_box=377,83,502,153 size=700x392
2026-12-03 15:47:49 UTC  CROP  P02 P02_c01.jpg scan_box=783,172,1003,270 size=700x312
2026-12-03 15:47:49 UTC  CROP  P05 P05_c01.jpg scan_box=747,1039,1207,1131 size=700x140
2026-12-03 15:47:50 UTC  CROP  P07 P07_c01.jpg scan_box=1011,1090,1097,1159 size=700x562
2026-12-03 15:47:50 UTC  CROP  P10 P10_c01.jpg scan_box=738,1430,1296,1525 size=700x119
2026-12-03 15:47:50 UTC  CROP  P10 P10_c02.jpg scan_box=1395,1429,1603,1500 size=700x239
2026-12-03 15:47:50 UTC  CROP  P12 P12_c01.jpg scan_box=193,1623,673,1701 size=700x114 on=G05
2026-12-03 15:47:50 UTC  CROP  P13 P13_c01.jpg scan_box=169,1756,266,1821 size=700x469
2026-12-03 15:47:51 UTC  CROP  P17 P17_c01.jpg scan_box=1358,2120,1656,2259 size=700x327
2026-12-03 15:47:51 UTC  CROP  P21 P21_c01.jpg scan_box=1238,1728,1633,1872 size=700x255 on=G05
2026-12-03 15:47:51 UTC  CROP  P21 P21_c02.jpg scan_box=1341,1879,1656,2089 size=700x467 on=G05
2026-12-03 15:47:51 UTC  CROP  X01 X01_c01.jpg scan_box=683,1121,926,1187 size=700x190 on=G03
2026-12-03 15:49:42 UTC  CROP  P17 P17_c02.jpg scan_box=1556,2198,1656,2254 size=700x392
2026-12-03 15:49:43 UTC  READINGS  places=9 letters=9 seen_sha256=502bad282b3d8d2fab2d815bccdfca34cac7c486dfc231719ec143dd1c21f31c
2026-12-03 15:51:19 UTC  APPLY  places=9 changed=9 page_sha256=8849974b935e1f3328aa864568c007469664fd423bc44ff707f9d27ce25f0fce answers_sha256=d78100d923d547b3e8cb5ca49394e116504d580eb3a40e115d2070106f5259e3 unknown_commands=0
2026-12-03 15:51:19 UTC  DONE  all conditions hold
```
