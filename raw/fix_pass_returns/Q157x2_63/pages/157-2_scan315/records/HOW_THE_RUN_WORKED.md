# How the run worked: Q157x2_63_157-2_315

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_63_157-2_315

Page: cote 157-2, scan 315. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:37 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 15:42:36 UTC  CROP  P02 P02_c01.jpg scan_box=547,170,926,256 size=700x159
2026-12-03 15:42:37 UTC  CROP  P03 P03_c01.jpg scan_box=298,456,499,538 size=700x286
2026-12-03 15:42:37 UTC  CROP  P05 P05_c01.jpg scan_box=447,721,736,818 size=700x235
2026-12-03 15:42:37 UTC  CROP  P06 P06_c01.jpg scan_box=1303,645,1528,739 size=700x292
2026-12-03 15:42:37 UTC  CROP  P09 P09_c01.jpg scan_box=638,1032,878,1123 size=700x265
2026-12-03 15:42:38 UTC  CROP  P11 P11_c01.jpg scan_box=823,1408,1057,1513 size=700x314
2026-12-03 15:42:38 UTC  CROP  P11 P11_c02.jpg scan_box=829,1509,1220,1638 size=700x231
2026-12-03 15:42:38 UTC  CROP  P14 P14_c01.jpg scan_box=568,1930,1152,2057 size=700x152
2026-12-03 15:42:38 UTC  CROP  P19 P19_c01.jpg scan_box=1231,1322,1664,1542 size=700x356 on=G04
2026-12-03 15:42:39 UTC  CROP  P19 P19_c02.jpg scan_box=1230,1532,1663,1709 size=700x286 on=G04
2026-12-03 15:42:39 UTC  CROP  P10 P10_c01.jpg scan_box=686,1204,827,1277 size=700x362 on=G03
2026-12-03 15:43:27 UTC  READINGS  places=8 letters=8 seen_sha256=6d5df8de1bc43495438cefd6f079e83e04bdeb3e00acf993152cae1084b950d4
2026-12-03 15:44:41 UTC  CROP  P14 P14_c02.jpg scan_box=284,1988,359,2093 size=500x700
2026-12-03 15:44:41 UTC  CROP  X01 X01_c01.jpg scan_box=714,169,923,258 size=700x298 on=G01
2026-12-03 15:45:42 UTC  APPLY  places=8 changed=7 page_sha256=8df45d94b944e85f31c5b346c124c936d034431c93cfe50eaf61974676879f31 answers_sha256=9efc0f6b438117103db2341af25b403afcc175eb22bb33f29a1727f60fbfd0fa unknown_commands=0
2026-12-03 15:45:43 UTC  DONE  all conditions hold
2026-12-03 16:01:52 UTC  DONE  all conditions hold
```
