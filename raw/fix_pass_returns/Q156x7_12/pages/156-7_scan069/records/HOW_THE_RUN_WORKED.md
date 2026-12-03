# How the run worked: Q156x7_12_156-7_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_12_156-7_069

Page: cote 156-7, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:38 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=13
2026-12-03 15:11:28 UTC  CROP  P01 P01_c01.jpg scan_box=564,212,796,310 size=700x296
2026-12-03 15:11:28 UTC  CROP  P02 P02_c01.jpg scan_box=825,391,1252,482 size=700x149
2026-12-03 15:11:29 UTC  CROP  P03 P03_c01.jpg scan_box=1436,706,1638,805 size=700x343
2026-12-03 15:11:29 UTC  CROP  P04 P04_c01.jpg scan_box=768,779,1418,869 size=700x97
2026-12-03 15:11:29 UTC  CROP  P05 P05_c01.jpg scan_box=440,819,675,903 size=700x250
2026-12-03 15:11:29 UTC  CROP  P06 P06_c01.jpg scan_box=998,799,1358,899 size=700x194
2026-12-03 15:11:29 UTC  CROP  P07 P07_c01.jpg scan_box=433,885,979,973 size=700x113
2026-12-03 15:11:30 UTC  CROP  P08 P08_c01.jpg scan_box=931,935,1509,1052 size=700x142
2026-12-03 15:11:30 UTC  CROP  P09 P09_c01.jpg scan_box=325,1239,718,1335 size=700x171
2026-12-03 15:11:30 UTC  CROP  P10 P10_c01.jpg scan_box=495,1404,608,1488 size=700x520
2026-12-03 15:11:30 UTC  CROP  P11 P11_c01.jpg scan_box=1055,1872,1321,2012 size=700x368
2026-12-03 15:11:31 UTC  CROP  P12 P12_c01.jpg scan_box=1150,2039,1269,2170 size=636x700
2026-12-03 15:11:31 UTC  CROP  P13 P13_c01.jpg scan_box=812,2203,1048,2315 size=700x332
2026-12-03 15:11:31 UTC  CROP  P15 P15_c01.jpg scan_box=26,832,311,1157 size=614x700 on=G02
2026-12-03 15:12:48 UTC  READINGS  places=14 letters=28 seen_sha256=53ae076af794beae9386c41e979bf861c693cb0cc2e8e5acc70e009c0b66c799
2026-12-03 15:13:52 UTC  CROP  P04 P04_c02.jpg scan_box=899,789,1064,851 size=700x263
2026-12-03 15:13:53 UTC  CROP  P06 P06_c02.jpg scan_box=1361,858,1658,929 size=700x167
2026-12-03 15:16:32 UTC  APPLY  places=14 changed=12 page_sha256=94f3a5fbf0182d8f65784356bdad791515ab5dfb1c6777ee83f8d93de0468bcd answers_sha256=1dd05c80b3d6515b4a6f142bd55c9e91e6182fddafe7bb06427a9419202b1f6d unknown_commands=0
2026-12-03 15:16:32 UTC  DONE  all conditions hold
2026-12-03 15:20:01 UTC  APPLY  places=14 changed=12 page_sha256=94f3a5fbf0182d8f65784356bdad791515ab5dfb1c6777ee83f8d93de0468bcd answers_sha256=343d1791aa8bb786fed6600ef32d7fc8e1eaf148774a87dcdf8ed09c69a9b5e9 unknown_commands=0
2026-12-03 15:20:01 UTC  DONE  all conditions hold
2026-12-03 15:31:57 UTC  DONE  all conditions hold
```
