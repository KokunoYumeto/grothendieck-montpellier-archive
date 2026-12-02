# How the run worked: Q93_15_93_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_15_93_218

Page: cote 93, scan 218. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:36 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 19:33:14 UTC  CROP  P01 P01_c01.jpg scan_box=90,175,195,260 size=700x567 on=G01
2026-12-02 19:33:15 UTC  CROP  P02 P02_c01.jpg scan_box=62,23,207,194 size=594x700 on=G01
2026-12-02 19:33:15 UTC  CROP  P03 P03_c01.jpg scan_box=196,1193,325,1413 size=410x700 on=G03
2026-12-02 19:33:16 UTC  CROP  P03 P03_c02.jpg scan_box=253,305,358,590 size=258x700 on=G02
2026-12-02 19:33:16 UTC  CROP  P04 P04_c01.jpg scan_box=435,1157,722,1582 size=473x700 on=G03
2026-12-02 19:33:17 UTC  CROP  P05 P05_c01.jpg scan_box=424,802,500,897 size=560x700 on=G03
2026-12-02 19:33:18 UTC  CROP  P05 P05_c02.jpg scan_box=548,227,641,552 size=200x700 on=G02
2026-12-02 19:33:18 UTC  CROP  P06 P06_c01.jpg scan_box=805,300,1003,669 size=376x700 on=G02
2026-12-02 19:33:19 UTC  CROP  P07 P07_c01.jpg scan_box=804,49,981,242 size=642x700 on=G02
2026-12-02 19:33:20 UTC  CROP  P08 P08_c01.jpg scan_box=1545,1190,1682,1439 size=385x700 on=G03
2026-12-02 19:33:21 UTC  CROP  P08 P08_c02.jpg scan_box=1694,1169,1821,1434 size=335x700 on=G03
2026-12-02 19:33:21 UTC  CROP  P10 P10_c01.jpg scan_box=1930,628,2024,873 size=269x700 on=G03
2026-12-02 19:33:22 UTC  CROP  P11 P11_c01.jpg scan_box=2025,851,2108,1028 size=328x700 on=G03
2026-12-02 19:33:23 UTC  CROP  P12 P12_c01.jpg scan_box=1995,242,2095,605 size=193x700 on=G02
2026-12-02 19:33:23 UTC  CROP  P14 P14_c01.jpg scan_box=11,628,114,784 size=462x700 on=page.jpg
2026-12-02 19:35:22 UTC  READINGS  places=12 letters=23 seen_sha256=587ad8af2cba04e009dd4907386ea2d0aeaec18fe3755a23b44df458b6f422aa
2026-12-02 19:36:13 UTC  CROP  P08 P08_c03.jpg scan_box=1506,407,1629,700 size=294x700 on=G02
2026-12-02 19:38:43 UTC  APPLY  places=12 changed=6 page_sha256=988b6e6e202292fc0f3996b23d7232baa373874a2a397ef1dfd6d42280f0a75c answers_sha256=0788a54b6d51e9e0d8384dc3f57086b5f5de61102c5359470ede73b41b9160b4 unknown_commands=0
2026-12-02 19:38:44 UTC  DONE  all conditions hold
```
