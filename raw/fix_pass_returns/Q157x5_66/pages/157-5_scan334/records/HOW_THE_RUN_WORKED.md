# How the run worked: Q157x5_66_157-5_334

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_66_157-5_334

Page: cote 157-5, scan 334. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:05:47 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-03 16:07:14 UTC  CROP  P02 P02_c01.jpg scan_box=856,434,1011,524 size=700x406
2026-12-03 16:07:14 UTC  CROP  P03 P03_c01.jpg scan_box=1266,1109,1537,1208 size=700x256
2026-12-03 16:07:14 UTC  CROP  P04 P04_c01.jpg scan_box=898,1420,1505,1557 size=700x158
2026-12-03 16:07:14 UTC  CROP  P06 P06_c01.jpg scan_box=1503,1548,1675,1635 size=700x354
2026-12-03 16:07:15 UTC  CROP  P07 P07_c01.jpg scan_box=274,1802,507,1892 size=700x270
2026-12-03 16:07:15 UTC  CROP  P08 P08_c01.jpg scan_box=724,1799,843,1885 size=700x506
2026-12-03 16:07:15 UTC  CROP  P11 P11_c01.jpg scan_box=1432,1862,1509,1960 size=550x700
2026-12-03 16:07:15 UTC  CROP  P11 P11_c02.jpg scan_box=972,2066,1101,2155 size=700x483
2026-12-03 16:07:16 UTC  CROP  P12 P12_c01.jpg scan_box=361,2119,546,2187 size=700x257
2026-12-03 16:07:16 UTC  CROP  P12 P12_c02.jpg scan_box=412,1153,696,1237 size=700x207 on=G03
2026-12-03 16:07:16 UTC  CROP  P14 P14_c01.jpg scan_box=1427,2164,1662,2260 size=700x286
2026-12-03 16:09:12 UTC  CROP  P12 P12_c03.jpg scan_box=470,901,682,1001 size=700x330 on=page.jpg
2026-12-03 16:09:41 UTC  READINGS  places=9 letters=9 seen_sha256=566e60a41d5f45530f145c7c5ddef26869397466e41e553776f95a34b602202c
2026-12-03 16:13:30 UTC  APPLY  places=9 changed=8 page_sha256=5729a5777bec4c3b059792d5b704af092bc576f5400e1f3a5df4a28f9347cd23 answers_sha256=122c01b81ea43bb86a9272adc3fa1171295bc6d7cb848c9ee5252144a2b3e56b unknown_commands=0
2026-12-03 16:13:30 UTC  DONE  all conditions hold
2026-12-03 16:14:00 UTC  DONE  all conditions hold
```
