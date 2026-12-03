# How the run worked: Q157x2_02_157-2_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_02_157-2_008

Page: cote 157-2, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:02:06 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-03 17:02:55 UTC  CROP  P01 P01_c01.jpg scan_box=1139,184,1395,284 size=700x273
2026-12-03 17:02:55 UTC  CROP  P04 P04_c01.jpg scan_box=327,600,663,699 size=700x206
2026-12-03 17:02:56 UTC  CROP  P05 P05_c01.jpg scan_box=561,706,817,851 size=700x396
2026-12-03 17:02:56 UTC  CROP  P06 P06_c01.jpg scan_box=981,823,1279,926 size=700x242
2026-12-03 17:02:56 UTC  CROP  P07 P07_c01.jpg scan_box=567,964,923,1070 size=700x208
2026-12-03 17:02:56 UTC  CROP  P07 P07_c02.jpg scan_box=942,1010,1231,1131 size=700x293
2026-12-03 17:02:57 UTC  CROP  P07 P07_c03.jpg scan_box=1247,988,1595,1120 size=700x266
2026-12-03 17:02:57 UTC  CROP  P08 P08_c01.jpg scan_box=446,1225,734,1326 size=700x245
2026-12-03 17:02:57 UTC  CROP  P09 P09_c01.jpg scan_box=1414,1557,1661,1693 size=700x385
2026-12-03 17:02:57 UTC  CROP  P12 P12_c01.jpg scan_box=628,2072,789,2149 size=700x335
2026-12-03 17:02:58 UTC  CROP  P14 P14_c01.jpg scan_box=16,708,510,1332 size=554x700 on=G02
2026-12-03 17:04:54 UTC  READINGS  places=9 letters=9 seen_sha256=cba97e81ffde7d35b741cc008298f3bdf565691cf50e1252f1ef46e12f5af053
2026-12-03 17:05:54 UTC  CROP  P09 P09_c02.jpg scan_box=1549,1500,1681,1728 size=405x700 on=page.jpg
2026-12-03 17:05:54 UTC  CROP  P14 P14_c02.jpg scan_box=312,751,484,906 size=700x631 on=G02
2026-12-03 17:07:10 UTC  APPLY  places=9 changed=6 page_sha256=68e3b74073e972c5a5d6c72a402f59c0b102164ff127cfe5465ec972418a7c9a answers_sha256=5a45ab8390cef4385903b8beaef206b0d2fcb6696f029c49c566dfd47b05737c unknown_commands=0
2026-12-03 17:07:10 UTC  DONE  all conditions hold
```
