# How the run worked: Q157x2_42_157-2_210

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_42_157-2_210

Page: cote 157-2, scan 210. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:09 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=27
2026-12-03 15:41:40 UTC  CROP  P01 P01_c01.jpg scan_box=583,95,829,183 size=700x250
2026-12-03 15:41:40 UTC  CROP  P04 P04_c01.jpg scan_box=1302,274,1488,368 size=700x354
2026-12-03 15:41:40 UTC  CROP  P05 P05_c01.jpg scan_box=431,388,726,497 size=700x259
2026-12-03 15:41:41 UTC  CROP  P09 P09_c01.jpg scan_box=1483,764,1585,848 size=700x576
2026-12-03 15:41:41 UTC  CROP  P11 P11_c01.jpg scan_box=638,988,1361,1109 size=700x117
2026-12-03 15:41:41 UTC  CROP  P12 P12_c01.jpg scan_box=534,1158,870,1261 size=700x215
2026-12-03 15:41:42 UTC  CROP  P15 P15_c01.jpg scan_box=257,1471,408,1608 size=700x635
2026-12-03 15:41:42 UTC  CROP  P16 P16_c01.jpg scan_box=840,1422,1305,1538 size=700x175
2026-12-03 15:41:42 UTC  CROP  P17 P17_c01.jpg scan_box=1317,1379,1646,1491 size=700x238
2026-12-03 15:41:43 UTC  CROP  P22 P22_c01.jpg scan_box=324,2126,687,2234 size=700x208
2026-12-03 15:41:43 UTC  CROP  P23 P23_c01.jpg scan_box=544,2120,853,2215 size=700x215
2026-12-03 15:41:43 UTC  CROP  P24 P24_c01.jpg scan_box=1488,2063,1651,2135 size=700x309
2026-12-03 15:41:43 UTC  CROP  P26 P26_c01.jpg scan_box=676,2239,984,2331 size=700x209
2026-12-03 15:41:44 UTC  CROP  P27 P27_c01.jpg scan_box=1010,2225,1073,2266 size=700x456
2026-12-03 15:41:44 UTC  CROP  P28 P28_c01.jpg scan_box=43,737,223,953 size=583x700 on=page.jpg
2026-12-03 15:41:44 UTC  CROP  P30 P30_c01.jpg scan_box=53,2144,361,2339 size=700x443
2026-12-03 15:41:44 UTC  CROP  P30 P30_c02.jpg scan_box=303,2090,665,2326 size=700x456
2026-12-03 15:43:31 UTC  CROP  P24 P24_c02.jpg scan_box=1472,2018,1676,2162 size=700x494 on=page.jpg
2026-12-03 15:44:51 UTC  READINGS  places=16 letters=16 seen_sha256=cc33740f46ba13e409194cd9545c23d35b86f59c25fff0daf620066ca7a622fa
2026-12-03 15:46:24 UTC  CROP  P30 P30_c03.jpg scan_box=211,2029,762,2341 size=700x396 on=page.jpg
2026-12-03 15:46:24 UTC  CROP  X01 X01_c01.jpg scan_box=334,615,610,725 size=700x279 on=G02
2026-12-03 15:48:31 UTC  APPLY  places=16 changed=14 page_sha256=c649810175f28987711d7fc67b7f95197c641ab0329684ac91af9cc277c89c6b answers_sha256=a070bee0d32aafb7a1301357d832e63b648cf6bdf26418485cfcf32d775c9222 unknown_commands=0
2026-12-03 15:48:31 UTC  DONE  all conditions hold
2026-12-03 16:07:45 UTC  DONE  all conditions hold
```
