# How the run worked: Q85_15_85_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_15_85_080

Page: cote 85, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 08:34:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:28:09 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=16
2026-12-03 08:28:51 UTC  CROP  P01 P01_c01.jpg scan_box=456,468,976,599 size=700x176
2026-12-03 08:28:52 UTC  CROP  P01 P01_c02.jpg scan_box=786,603,1286,765 size=700x227
2026-12-03 08:28:52 UTC  CROP  P02 P02_c01.jpg scan_box=245,750,1594,828 size=700x40
2026-12-03 08:28:53 UTC  CROP  P03 P03_c01.jpg scan_box=262,862,863,937 size=700x87
2026-12-03 08:28:53 UTC  CROP  P06 P06_c01.jpg scan_box=476,1036,664,1110 size=700x276
2026-12-03 08:28:53 UTC  CROP  P07 P07_c01.jpg scan_box=543,1117,850,1197 size=700x182
2026-12-03 08:28:54 UTC  CROP  P11 P11_c01.jpg scan_box=539,1647,792,1779 size=700x365
2026-12-03 08:28:54 UTC  CROP  P11 P11_c02.jpg scan_box=658,1712,950,1872 size=700x384
2026-12-03 08:28:55 UTC  CROP  P12 P12_c01.jpg scan_box=392,1975,660,2059 size=700x219
2026-12-03 08:28:55 UTC  CROP  P13 P13_c01.jpg scan_box=676,2163,1374,2251 size=700x88
2026-12-03 08:28:56 UTC  CROP  P14 P14_c01.jpg scan_box=1092,2264,1551,2343 size=700x120
2026-12-03 08:28:56 UTC  CROP  P15 P15_c01.jpg scan_box=852,2293,1143,2342 size=700x118
2026-12-03 08:28:57 UTC  CROP  P17 P17_c01.jpg scan_box=23,490,253,688 size=700x603
2026-12-03 08:30:08 UTC  CROP  P13 P13_c02.jpg scan_box=1239,2193,1356,2244 size=700x305
2026-12-03 08:30:54 UTC  READINGS  places=11 letters=22 seen_sha256=9ec6b9bc5ff95e5cb2aaabe7a6d042063f8e14c96cbba2546956298eedb811ce
2026-12-03 08:34:02 UTC  APPLY  places=11 changed=5 page_sha256=da4a9601a619667f9f906394ef3d648eebdf6057551ae40995de2cdeaa4825c8 answers_sha256=995e638334f97e67f94eaa86cfaa1459dcd074f79250bdca914e585dd3b4bcb1 unknown_commands=0
2026-12-03 08:34:02 UTC  DONE  all conditions hold
```
