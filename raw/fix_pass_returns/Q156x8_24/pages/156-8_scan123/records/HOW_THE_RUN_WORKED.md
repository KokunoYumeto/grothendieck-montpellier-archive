# How the run worked: Q156x8_24_156-8_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_24_156-8_123

Page: cote 156-8, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:36 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-03 15:32:44 UTC  CROP  P02 P02_c01.jpg scan_box=364,340,448,417 size=700x642
2026-12-03 15:32:44 UTC  CROP  P03 P03_c01.jpg scan_box=869,258,1588,391 size=700x129
2026-12-03 15:32:44 UTC  CROP  P04 P04_c01.jpg scan_box=395,431,586,497 size=700x242
2026-12-03 15:32:44 UTC  CROP  P05 P05_c01.jpg scan_box=876,362,1248,439 size=700x145
2026-12-03 15:32:44 UTC  CROP  P05 P05_c02.jpg scan_box=1232,355,1671,458 size=700x164
2026-12-03 15:32:45 UTC  CROP  P06 P06_c01.jpg scan_box=691,515,1118,602 size=700x143
2026-12-03 15:32:45 UTC  CROP  P06 P06_c02.jpg scan_box=1410,514,1661,602 size=700x245
2026-12-03 15:32:45 UTC  CROP  P07 P07_c01.jpg scan_box=296,638,644,791 size=700x308
2026-12-03 15:32:45 UTC  CROP  P08 P08_c01.jpg scan_box=1023,759,1130,870 size=675x700
2026-12-03 15:32:46 UTC  CROP  P08 P08_c02.jpg scan_box=1220,727,1427,898 size=700x578
2026-12-03 15:32:46 UTC  CROP  P09 P09_c01.jpg scan_box=636,933,890,1028 size=700x262
2026-12-03 15:32:46 UTC  CROP  P10 P10_c01.jpg scan_box=1044,932,1349,998 size=700x151
2026-12-03 15:32:46 UTC  CROP  P14 P14_c01.jpg scan_box=625,1558,784,1636 size=700x343
2026-12-03 15:32:47 UTC  CROP  P15 P15_c01.jpg scan_box=1012,1545,1257,1623 size=700x223
2026-12-03 15:32:47 UTC  CROP  P17 P17_c01.jpg scan_box=661,1892,1329,2000 size=700x113
2026-12-03 15:32:47 UTC  CROP  P18 P18_c01.jpg scan_box=984,2040,1441,2151 size=700x170
2026-12-03 15:32:47 UTC  CROP  P20 P20_c01.jpg scan_box=28,1948,433,2197 size=700x430 on=page.jpg
2026-12-03 15:34:27 UTC  READINGS  places=14 letters=27 seen_sha256=198f17663204f10d34831f186853eef6310117afb5aeaf0914cde9bef4b089ef
2026-12-03 15:37:09 UTC  APPLY  places=14 changed=10 page_sha256=e80616d0a6da94ed02dadc47dacfea260913d53af24e0d30360b016b00bfa990 answers_sha256=d14b7a51572846edaba94c791234e8851ba39ba935cd0a3ba4eb7027cc0e4d92 unknown_commands=0
2026-12-03 15:37:09 UTC  DONE  all conditions hold
2026-12-03 15:44:12 UTC  DONE  all conditions hold
```
