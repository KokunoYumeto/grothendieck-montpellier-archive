# How the run worked: Q134x2_16_134-2_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_16_134-2_027

Page: cote 134-2, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:46 UTC  PLACES  places=16 pictures=8 his=0 placed_by_map=53
2026-12-02 12:35:08 UTC  CROP  P08 P08_c01.jpg scan_box=1495,227,1562,317 size=521x700
2026-12-02 12:35:08 UTC  CROP  P22 P22_c01.jpg scan_box=1442,558,1638,633 size=700x268
2026-12-02 12:35:09 UTC  CROP  P26 P26_c01.jpg scan_box=649,757,715,840 size=557x700
2026-12-02 12:35:09 UTC  CROP  P27 P27_c01.jpg scan_box=771,752,836,843 size=500x700
2026-12-02 12:35:09 UTC  CROP  P28 P28_c01.jpg scan_box=869,775,930,829 size=700x620
2026-12-02 12:35:09 UTC  CROP  P30 P30_c01.jpg scan_box=1180,751,1250,846 size=516x700
2026-12-02 12:35:09 UTC  CROP  P34 P34_c01.jpg scan_box=820,1117,881,1164 size=700x539
2026-12-02 12:35:09 UTC  CROP  P37 P37_c01.jpg scan_box=889,1203,990,1248 size=700x312
2026-12-02 12:35:10 UTC  CROP  P40 P40_c01.jpg scan_box=750,1340,1087,1394 size=700x112
2026-12-02 12:35:10 UTC  CROP  P43 P43_c01.jpg scan_box=1252,1656,1308,1712 size=700x700
2026-12-02 12:35:10 UTC  CROP  P47 P47_c01.jpg scan_box=321,1977,560,2028 size=700x149
2026-12-02 12:35:10 UTC  CROP  P50 P50_c01.jpg scan_box=734,2139,874,2196 size=700x285
2026-12-02 12:35:11 UTC  CROP  P51 P51_c01.jpg scan_box=1087,2142,1226,2193 size=700x257
2026-12-02 12:35:11 UTC  CROP  P52 P52_c01.jpg scan_box=422,2187,488,2241 size=700x573
2026-12-02 12:35:11 UTC  CROP  P53 P53_c01.jpg scan_box=752,2185,805,2240 size=675x700
2026-12-02 12:35:11 UTC  CROP  P54 P54_c01.jpg scan_box=786,35,930,140 size=700x510
2026-12-02 12:36:56 UTC  READINGS  places=16 letters=16 seen_sha256=686e2cedc91e516e49fdbcd65ef8a6eae3d92a38478f50e7d3e40cc4381d2ded
2026-12-02 12:38:50 UTC  CROP  X04 X04_c01.jpg scan_box=608,989,886,1040 size=700x128 on=G04
2026-12-02 12:38:50 UTC  CROP  X01 X01_c01.jpg scan_box=628,123,737,213 size=700x578 on=G01
2026-12-02 12:38:51 UTC  CROP  X02 X02_c01.jpg scan_box=1030,753,1124,843 size=700x670 on=G03
2026-12-02 12:38:51 UTC  CROP  X03 X03_c01.jpg scan_box=1386,753,1475,846 size=670x700 on=G03
2026-12-02 12:40:24 UTC  APPLY  places=16 changed=20 page_sha256=e40f6612b5aa43fe594c42820302dfa5070eff67a15bab8262e13ea5c34fccc6 answers_sha256=9dd65c8f227da8b176168d8fad140456cb69211f6fd0f8c78d85b31c2644e543 unknown_commands=0
2026-12-02 12:40:25 UTC  DONE  all conditions hold
2026-12-02 12:59:12 UTC  DONE  all conditions hold
```
