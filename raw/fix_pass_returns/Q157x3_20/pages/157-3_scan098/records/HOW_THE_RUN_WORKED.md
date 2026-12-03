# How the run worked: Q157x3_20_157-3_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_20_157-3_098

Page: cote 157-3, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:26 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=24
2026-12-03 15:30:57 UTC  CROP  P01 P01_c01.jpg scan_box=492,87,620,169 size=700x448
2026-12-03 15:30:57 UTC  CROP  P02 P02_c01.jpg scan_box=755,77,905,159 size=700x383
2026-12-03 15:30:57 UTC  CROP  P03 P03_c01.jpg scan_box=1503,52,1625,155 size=700x591
2026-12-03 15:30:57 UTC  CROP  P04 P04_c01.jpg scan_box=345,141,861,204 size=700x85
2026-12-03 15:30:58 UTC  CROP  P07 P07_c01.jpg scan_box=458,622,562,733 size=656x700
2026-12-03 15:30:58 UTC  CROP  P09 P09_c01.jpg scan_box=775,771,914,860 size=700x448
2026-12-03 15:30:58 UTC  CROP  P13 P13_c01.jpg scan_box=919,900,1264,1001 size=700x205
2026-12-03 15:30:58 UTC  CROP  P17 P17_c01.jpg scan_box=922,1096,1049,1199 size=700x568
2026-12-03 15:30:58 UTC  CROP  P19 P19_c01.jpg scan_box=478,1294,612,1378 size=700x439
2026-12-03 15:30:59 UTC  CROP  P20 P20_c01.jpg scan_box=576,1464,714,1605 size=685x700
2026-12-03 15:30:59 UTC  CROP  P20 P20_c02.jpg scan_box=895,1388,1078,1542 size=700x589
2026-12-03 15:30:59 UTC  CROP  P21 P21_c01.jpg scan_box=473,1905,912,2073 size=700x268
2026-12-03 15:31:00 UTC  CROP  P22 P22_c01.jpg scan_box=1322,2014,1514,2094 size=700x292 on=G04
2026-12-03 15:31:00 UTC  CROP  P25 P25_c01.jpg scan_box=250,2162,309,2218 size=700x664 on=G04
2026-12-03 15:32:31 UTC  CROP  P03 P03_c02.jpg scan_box=1325,63,1504,156 size=700x364
2026-12-03 15:33:10 UTC  READINGS  places=13 letters=13 seen_sha256=e47b3c41f1c92f4e1640bbed9f39d6d1b4c70233724d88f4d83d1b009ce07572
2026-12-03 15:35:51 UTC  CROP-REFUSED  P25 used=15 cap=15
2026-12-03 15:37:09 UTC  APPLY  places=13 changed=9 page_sha256=8f62cf131df27cfed2c9e98e26be65b44b462f8b2b4e5813b3fa941e149385c7 answers_sha256=9ce94d8b7ba6f243a74c98a307b9023e7d03f4ab8afee08fcc45c94837615719 unknown_commands=0
2026-12-03 15:37:09 UTC  DONE  all conditions hold
2026-12-03 15:55:11 UTC  DONE  all conditions hold
```
