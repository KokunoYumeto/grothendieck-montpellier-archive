# How the run worked: Q57_04_57_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_04_57_041

Page: cote 57, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 12:33:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:52 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=15
2026-12-03 12:11:00 UTC  CROP  P01 P01_c01.jpg scan_box=1375,427,1627,522 size=700x264
2026-12-03 12:11:00 UTC  CROP  P02 P02_c01.jpg scan_box=275,772,357,854 size=700x700
2026-12-03 12:11:00 UTC  CROP  P03 P03_c01.jpg scan_box=653,767,917,852 size=700x225
2026-12-03 12:11:00 UTC  CROP  P04 P04_c01.jpg scan_box=947,759,1054,841 size=700x536
2026-12-03 12:11:00 UTC  CROP  P05 P05_c01.jpg scan_box=1297,782,1521,850 size=700x212
2026-12-03 12:11:00 UTC  CROP  P07 P07_c01.jpg scan_box=696,1138,859,1212 size=700x318
2026-12-03 12:11:01 UTC  CROP  P09 P09_c01.jpg scan_box=571,1540,666,1606 size=700x486
2026-12-03 12:11:01 UTC  CROP  P10 P10_c01.jpg scan_box=676,1729,823,1814 size=700x405
2026-12-03 12:11:01 UTC  CROP  P12 P12_c01.jpg scan_box=1072,1919,1549,2012 size=700x136
2026-12-03 12:11:01 UTC  CROP  P13 P13_c01.jpg scan_box=967,2067,1076,2135 size=700x437
2026-12-03 12:11:01 UTC  CROP  P14 P14_c01.jpg scan_box=1074,2056,1296,2125 size=700x218
2026-12-03 12:11:01 UTC  CROP  P15 P15_c01.jpg scan_box=1287,2039,1474,2130 size=700x341
2026-12-03 12:13:01 UTC  READINGS  places=13 letters=26 seen_sha256=9b14cdb473a21df3dd1e351fcdc92f7f9cfc1b5bcbf4c5e0614b0c53f20d8aae
2026-12-03 12:14:19 UTC  CROP  X01 X01_c01.jpg scan_box=348,1926,419,2004 size=637x700 on=G04
2026-12-03 12:14:19 UTC  CROP  P14 P14_c02.jpg scan_box=1272,2054,1472,2114 size=700x210
2026-12-03 12:16:34 UTC  CROP  X01 X01_c02.jpg scan_box=1342,1531,1542,1630 size=700x346 on=G03
2026-12-03 12:18:08 UTC  APPLY  places=13 changed=6 page_sha256=496645825769b6190d269bf2e228798e49317cfe12910baa35c99048fef2bdba answers_sha256=9a84d8fdd367d0315ac297e30a0af652e36fabe2f6b0aa3ff7ae23ba8dac3777 unknown_commands=0
2026-12-03 12:18:24 UTC  APPLY  places=13 changed=6 page_sha256=fcdf43fc2028a8de64ee1b7be55076000bb68cdc6823910c5c4eb9eb24938d12 answers_sha256=838f24ac24016cc631ba8d46b15d8c4aa7129bc5e3876729aaaacb2bbaa97400 unknown_commands=0
2026-12-03 12:18:24 UTC  DONE  all conditions hold
2026-12-03 12:33:49 UTC  DONE  all conditions hold
```
