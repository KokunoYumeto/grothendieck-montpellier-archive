# How the run worked: Q148s_01_148_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_01_148_002

Page: cote 148, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:49 UTC  PLACES  places=14 pictures=9 his=0 placed_by_map=16
2026-12-02 15:41:17 UTC  CROP  P01 P01_c01.jpg scan_box=1145,24,1657,125 size=700x138
2026-12-02 15:41:17 UTC  CROP  P02 P02_c01.jpg scan_box=719,412,1035,482 size=700x155
2026-12-02 15:41:17 UTC  CROP  P02 P02_c02.jpg scan_box=233,326,400,418 size=700x386
2026-12-02 15:41:17 UTC  CROP  P03 P03_c01.jpg scan_box=540,621,781,792 size=700x497
2026-12-02 15:41:17 UTC  CROP  P08 P08_c01.jpg scan_box=1267,996,1675,1085 size=700x153
2026-12-02 15:41:18 UTC  CROP  P09 P09_c01.jpg scan_box=219,1122,543,1350 size=700x493
2026-12-02 15:41:18 UTC  CROP  P10 P10_c01.jpg scan_box=554,1422,907,1742 size=700x635
2026-12-02 15:41:18 UTC  CROP  P11 P11_c01.jpg scan_box=1182,1450,1629,1667 size=700x340
2026-12-02 15:41:18 UTC  CROP  P12 P12_c01.jpg scan_box=1386,1681,1660,1773 size=700x235
2026-12-02 15:41:18 UTC  CROP  P13 P13_c01.jpg scan_box=993,1836,1099,1888 size=700x343
2026-12-02 15:41:18 UTC  CROP  P14 P14_c01.jpg scan_box=834,1888,1158,2011 size=700x266
2026-12-02 15:41:19 UTC  CROP  P15 P15_c01.jpg scan_box=435,2103,676,2184 size=700x235
2026-12-02 15:41:19 UTC  CROP  P16 P16_c01.jpg scan_box=453,2206,681,2294 size=700x270
2026-12-02 15:41:19 UTC  CROP  P18 P18_c01.jpg scan_box=188,1178,383,1276 size=700x352 on=G04
2026-12-02 15:41:19 UTC  CROP  P19 P19_c01.jpg scan_box=1272,1178,1632,1401 size=700x434 on=M01
2026-12-02 15:41:46 UTC  CROP  P09 P09_c02.jpg scan_box=403,1127,602,1309 size=700x640
2026-12-02 15:41:46 UTC  CROP  P18 P18_c02.jpg scan_box=1221,1079,1553,1209 size=700x274 on=G04
2026-12-02 15:41:46 UTC  CROP  P03 P03_c02.jpg scan_box=829,628,1335,719 size=700x126
2026-12-02 15:42:49 UTC  READINGS  places=14 letters=14 seen_sha256=e9c4c64a9234f4501033dfb738d84bc5a878f43578544b4eecb6643cacbcad27
2026-12-02 15:43:47 UTC  CROP  P08 P08_c02.jpg scan_box=1231,1124,1541,1208 size=700x190
2026-12-02 15:43:47 UTC  CROP  P01 P01_c02.jpg scan_box=1548,39,1680,188 size=620x700 on=page.jpg
2026-12-02 15:45:55 UTC  APPLY  places=14 changed=8 page_sha256=a2784b4a57e22b6b5141f1ddf13d3c5ef360b134b5508873d3671db04b53d9f4 answers_sha256=b5c2938b10e01e4c1827712db692009cc16f40a4aeef7314f9465a4d255d4179 unknown_commands=1
2026-12-02 15:45:55 UTC  DONE  all conditions hold
```
