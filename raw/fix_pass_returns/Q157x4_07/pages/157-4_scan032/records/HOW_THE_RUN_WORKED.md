# How the run worked: Q157x4_07_157-4_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_07_157-4_032

Page: cote 157-4, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:39:36 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-03 20:39:55 UTC  CROP  P01 P01_c01.jpg scan_box=950,26,1030,81 size=700x481
2026-12-03 20:39:55 UTC  CROP  P02 P02_c01.jpg scan_box=98,57,175,119 size=700x564
2026-12-03 20:39:55 UTC  CROP  P03 P03_c01.jpg scan_box=297,116,595,182 size=700x155
2026-12-03 20:39:55 UTC  CROP  P04 P04_c01.jpg scan_box=682,1168,1107,1306 size=700x227
2026-12-03 20:39:55 UTC  CROP  P04 P04_c02.jpg scan_box=439,804,1419,942 size=700x99
2026-12-03 20:39:55 UTC  CROP  P04 P04_c03.jpg scan_box=1163,222,1665,508 size=700x399
2026-12-03 20:39:55 UTC  CROP  P04 P04_c04.jpg scan_box=155,414,911,544 size=700x120
2026-12-03 20:39:55 UTC  CROP  P06 P06_c01.jpg scan_box=1072,1427,1190,1516 size=700x528
2026-12-03 20:39:55 UTC  CROP  P07 P07_c01.jpg scan_box=843,1507,1107,1590 size=700x220
2026-12-03 20:39:55 UTC  CROP  P08 P08_c01.jpg scan_box=223,1586,1051,1703 size=700x99
2026-12-03 20:39:55 UTC  CROP  P10 P10_c01.jpg scan_box=192,1842,1018,1979 size=700x116
2026-12-03 20:39:56 UTC  CROP  P10 P10_c02.jpg scan_box=1060,1850,1322,1989 size=700x371
2026-12-03 20:39:56 UTC  CROP  P11 P11_c01.jpg scan_box=698,1919,1143,2037 size=700x186
2026-12-03 20:39:56 UTC  CROP  P13 P13_c01.jpg scan_box=887,2101,1137,2186 size=700x238
2026-12-03 20:39:56 UTC  CROP  P14 P14_c01.jpg scan_box=803,2160,1200,2346 size=700x328
2026-12-03 20:40:23 UTC  READINGS  places=11 letters=11 seen_sha256=29963de6b49a59142ce51df51d057cc358568eb39c87dcff4b6770c9f5601604
2026-12-03 20:41:11 UTC  APPLY  places=11 changed=4 page_sha256=21f0334b666598ceddb8823fa5c23c2c108e39a34da7906eda24a03ea338aaf9 answers_sha256=bee03814034dadbe307425c4e877ad334eb66417ddd8c04e1469629ab110078a unknown_commands=0
2026-12-03 20:41:11 UTC  DONE  all conditions hold
2026-12-03 20:45:04 UTC  DONE  all conditions hold
```
