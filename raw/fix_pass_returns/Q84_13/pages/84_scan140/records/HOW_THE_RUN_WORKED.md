# How the run worked: Q84_13_84_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_13_84_140

Page: cote 84, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:22 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=15
2026-12-02 11:46:46 UTC  CROP  P01 P01_c01.jpg scan_box=210,13,402,296 size=475x700
2026-12-02 11:46:47 UTC  CROP  P02 P02_c01.jpg scan_box=1062,16,1328,234 size=700x574
2026-12-02 11:46:47 UTC  CROP  P02 P02_c02.jpg scan_box=984,235,1336,405 size=700x338
2026-12-02 11:46:47 UTC  CROP  P03 P03_c01.jpg scan_box=1134,363,1512,452 size=700x165
2026-12-02 11:46:47 UTC  CROP  P03 P03_c02.jpg scan_box=789,408,1078,505 size=700x235
2026-12-02 11:46:48 UTC  CROP  P04 P04_c01.jpg scan_box=471,534,763,624 size=700x216
2026-12-02 11:46:48 UTC  CROP  P04 P04_c02.jpg scan_box=1020,612,1309,684 size=700x174
2026-12-02 11:46:48 UTC  CROP  P05 P05_c01.jpg scan_box=1006,710,1153,875 size=624x700
2026-12-02 11:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=248,962,447,1063 size=700x355
2026-12-02 11:46:49 UTC  CROP  P06 P06_c02.jpg scan_box=960,1043,1484,1138 size=700x127
2026-12-02 11:46:49 UTC  CROP  P07 P07_c01.jpg scan_box=1073,1128,1503,1212 size=700x137
2026-12-02 11:46:49 UTC  CROP  P08 P08_c01.jpg scan_box=169,1227,484,1390 size=700x362
2026-12-02 11:46:49 UTC  CROP  P09 P09_c01.jpg scan_box=484,1267,923,1362 size=700x151
2026-12-02 11:46:50 UTC  CROP  P10 P10_c01.jpg scan_box=648,1357,903,1513 size=700x428
2026-12-02 11:46:50 UTC  CROP  P10 P10_c02.jpg scan_box=620,1478,817,1577 size=700x352
2026-12-02 11:46:50 UTC  CROP  P11 P11_c01.jpg scan_box=227,1552,617,1614 size=700x111
2026-12-02 11:46:50 UTC  CROP  P12 P12_c01.jpg scan_box=315,1617,698,1749 size=700x241
2026-12-02 11:46:51 UTC  CROP  P13 P13_c01.jpg scan_box=826,1554,1134,1701 size=700x334
2026-12-02 11:46:51 UTC  CROP  P13 P13_c02.jpg scan_box=1132,1524,1545,1641 size=700x198
2026-12-02 11:46:51 UTC  CROP  P14 P14_c01.jpg scan_box=851,1669,1545,1790 size=700x122
2026-12-02 11:46:51 UTC  CROP  P15 P15_c01.jpg scan_box=1155,1880,1439,1966 size=700x212
2026-12-02 11:46:52 UTC  CROP  P16 P16_c01.jpg scan_box=102,1983,590,2179 size=700x281 on=G06
2026-12-02 11:48:39 UTC  READINGS  places=16 letters=29 seen_sha256=2162b365e28bc298c413d80bf0ef7978227cac9ece70c5d105092aa9c2af993b
2026-12-02 11:50:13 UTC  CROP  P02 P02_c03.jpg scan_box=662,159,733,217 size=700x572
2026-12-02 11:50:14 UTC  CROP  P02 P02_c04.jpg scan_box=841,173,955,217 size=700x270
2026-12-02 11:50:14 UTC  CROP  P02 P02_c05.jpg scan_box=1042,151,1136,209 size=700x432
2026-12-02 11:50:14 UTC  CROP  P09 P09_c02.jpg scan_box=171,1294,377,1397 size=700x350
2026-12-02 11:50:14 UTC  CROP  P16 P16_c02.jpg scan_box=764,1929,843,2086 size=352x700 on=G06
2026-12-02 11:51:21 UTC  CROP  P06 P06_c03.jpg scan_box=1331,1034,1499,1116 size=700x342
2026-12-02 11:53:01 UTC  APPLY  places=16 changed=14 page_sha256=cbb5a007022a7b40af782d7da9e27b414818eb9c249adb24dc9bb82e6aebb78a answers_sha256=cd269cc08e49fd5893aa4689c82f4ea5c448090a6bbb6401054eb65a621a3c37 unknown_commands=1
2026-12-02 11:53:01 UTC  DONE  all conditions hold
2026-12-02 11:54:44 UTC  APPLY  places=16 changed=14 page_sha256=7ce677ad28673855f2861179ffd2fe5c75ae7b7f669bb89a4ed5435f356add26 answers_sha256=cd4aa4f8081cfcde0a3b144a44d1c541cd0cc72caa9c28d28326401f465c4c54 unknown_commands=0
2026-12-02 11:54:44 UTC  DONE  all conditions hold
2026-12-02 12:16:24 UTC  DONE  all conditions hold
```
