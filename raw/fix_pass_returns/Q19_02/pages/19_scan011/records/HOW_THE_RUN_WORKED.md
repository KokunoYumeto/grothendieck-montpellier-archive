# How the run worked: Q19_02_19_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_02_19_011

Page: cote 19, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 10:21:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 10:01:27 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-02 10:03:09 UTC  CROP  P01 P01_c01.jpg scan_box=254,58,748,122 size=700x91
2026-12-02 10:03:09 UTC  CROP  P02 P02_c01.jpg scan_box=539,104,739,176 size=700x252
2026-12-02 10:03:10 UTC  CROP  P04 P04_c01.jpg scan_box=1148,55,1484,177 size=700x254
2026-12-02 10:03:10 UTC  CROP  P05 P05_c01.jpg scan_box=474,367,581,506 size=539x700
2026-12-02 10:03:10 UTC  CROP  P05 P05_c02.jpg scan_box=889,333,1040,513 size=587x700
2026-12-02 10:03:10 UTC  CROP  P05 P05_c03.jpg scan_box=1379,365,1650,452 size=700x225
2026-12-02 10:03:10 UTC  CROP  P06 P06_c01.jpg scan_box=323,529,882,635 size=700x133
2026-12-02 10:03:10 UTC  CROP  P07 P07_c01.jpg scan_box=640,683,988,810 size=700x255
2026-12-02 10:03:10 UTC  CROP  P07 P07_c02.jpg scan_box=654,932,1059,1043 size=700x192
2026-12-02 10:03:11 UTC  CROP  P08 P08_c01.jpg scan_box=305,1220,468,1299 size=700x339
2026-12-02 10:03:11 UTC  CROP  P13 P13_c01.jpg scan_box=308,1382,417,1455 size=700x469
2026-12-02 10:03:11 UTC  CROP  P14 P14_c01.jpg scan_box=797,1619,1428,1746 size=700x141
2026-12-02 10:03:11 UTC  CROP  P14 P14_c02.jpg scan_box=964,1722,1486,1857 size=700x181
2026-12-02 10:03:11 UTC  CROP  P15 P15_c01.jpg scan_box=318,1939,430,2051 size=700x700
2026-12-02 10:03:11 UTC  CROP  P16 P16_c01.jpg scan_box=1012,1881,1423,2006 size=700x213
2026-12-02 10:03:11 UTC  CROP  P17 P17_c01.jpg scan_box=265,2028,383,2123 size=700x564 on=page.jpg
2026-12-02 10:04:46 UTC  READINGS  places=12 letters=23 seen_sha256=82db564e1b660beb54489cb87b170910faaa295cd377780f0d50a74debbec5d4
2026-12-02 10:06:13 UTC  CROP  P09 P09_c01.jpg scan_box=644,1153,1247,1311 size=700x183 on=G05
2026-12-02 10:08:43 UTC  APPLY  places=12 changed=3 page_sha256=13c29f2aebfd79c8c2a4725292ff52d6c3451aaae7245c0c6035f7af64b0181a answers_sha256=2701f9f614fe5519558f915acd0e600b321e16811d11c7919f35f6d194e40255 unknown_commands=0
2026-12-02 10:08:44 UTC  DONE  all conditions hold
2026-12-02 10:21:05 UTC  DONE  all conditions hold
```
