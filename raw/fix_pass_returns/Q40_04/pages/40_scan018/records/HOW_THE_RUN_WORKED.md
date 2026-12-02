# How the run worked: Q40_04_40_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_04_40_018

Page: cote 40, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:31:45 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-02 11:33:22 UTC  CROP  P01 P01_c01.jpg scan_box=1110,36,1214,160 size=587x700
2026-12-02 11:33:22 UTC  CROP  P03 P03_c01.jpg scan_box=227,226,332,311 size=700x567
2026-12-02 11:33:22 UTC  CROP  P04 P04_c01.jpg scan_box=1413,247,1494,315 size=700x588
2026-12-02 11:33:23 UTC  CROP  P05 P05_c01.jpg scan_box=232,336,524,441 size=700x252
2026-12-02 11:33:23 UTC  CROP  P06 P06_c01.jpg scan_box=1074,332,1497,426 size=700x156
2026-12-02 11:33:23 UTC  CROP  P07 P07_c01.jpg scan_box=242,446,579,544 size=700x204
2026-12-02 11:33:23 UTC  CROP  P08 P08_c01.jpg scan_box=437,581,621,687 size=700x403
2026-12-02 11:33:23 UTC  CROP  P09 P09_c01.jpg scan_box=1338,632,1645,701 size=700x157
2026-12-02 11:33:23 UTC  CROP  P11 P11_c01.jpg scan_box=274,833,465,925 size=700x337
2026-12-02 11:33:24 UTC  CROP  P12 P12_c01.jpg scan_box=712,1273,1047,1368 size=700x199
2026-12-02 11:33:24 UTC  CROP  P14 P14_c01.jpg scan_box=323,1500,449,1578 size=700x433
2026-12-02 11:33:24 UTC  CROP  P17 P17_c01.jpg scan_box=1519,1539,1636,1601 size=700x371
2026-12-02 11:34:13 UTC  CROP  P02 P02_c01.jpg scan_box=1422,77,1543,144 size=700x388
2026-12-02 11:34:13 UTC  CROP  P06 P06_c02.jpg scan_box=1182,348,1258,424 size=700x700
2026-12-02 11:34:14 UTC  CROP  P19 P19_c01.jpg scan_box=1334,1686,1505,1772 size=700x352
2026-12-02 11:34:14 UTC  CROP  P19 P19_c02.jpg scan_box=1562,1684,1723,1819 size=700x587 on=page.jpg
2026-12-02 11:34:14 UTC  CROP  P20 P20_c01.jpg scan_box=1451,1790,1623,1891 size=700x411
2026-12-02 11:34:14 UTC  CROP  P21 P21_c01.jpg scan_box=823,1888,1086,1962 size=700x197
2026-12-02 11:34:14 UTC  CROP  P23 P23_c01.jpg scan_box=698,1957,1081,2151 size=700x355
2026-12-02 11:34:14 UTC  CROP  P23 P23_c02.jpg scan_box=1074,1961,1379,2147 size=700x427
2026-12-02 11:34:14 UTC  CROP  P23 P23_c03.jpg scan_box=724,2138,1361,2211 size=700x80
2026-12-02 11:34:48 UTC  CROP  P23 P23_c04.jpg scan_box=1161,2087,1384,2143 size=700x176
2026-12-02 11:35:25 UTC  READINGS  places=17 letters=34 seen_sha256=e1c66b87cdc192aa5428e01887fc7290635a8530d69b069abfb60c108d5dcf39
2026-12-02 11:37:26 UTC  APPLY  places=17 changed=6 page_sha256=ba9b9ff943b670c1cbe5e98e56db18b4de37802039ce04859f6b986608a3bc72 answers_sha256=0c9cb1c37dc22a53af64f3ac736a097fa855a6b04752beee2a84193dc756a33b unknown_commands=0
2026-12-02 11:37:26 UTC  DONE  all conditions hold
2026-12-02 12:06:50 UTC  APPLY  places=17 changed=6 page_sha256=ba9b9ff943b670c1cbe5e98e56db18b4de37802039ce04859f6b986608a3bc72 answers_sha256=fd3f415731977a4890d0b4c9afeb70452a2e978236f2dfd6895761bf5e3606a0 unknown_commands=0
2026-12-02 12:06:50 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
