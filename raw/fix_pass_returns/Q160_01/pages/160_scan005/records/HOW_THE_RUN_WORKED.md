# How the run worked: Q160_01_160_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_01_160_005

Page: cote 160, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:58 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=36
2026-12-02 08:37:05 UTC  CROP  P01 P01_c01.jpg scan_box=653,75,1108,148 size=700x112
2026-12-02 08:37:05 UTC  CROP  P03 P03_c01.jpg scan_box=1370,97,1618,173 size=700x215
2026-12-02 08:37:06 UTC  CROP  P04 P04_c01.jpg scan_box=410,143,819,238 size=700x163
2026-12-02 08:37:06 UTC  CROP  P06 P06_c01.jpg scan_box=218,346,316,446 size=686x700
2026-12-02 08:37:06 UTC  CROP  P09 P09_c01.jpg scan_box=1179,343,1418,415 size=700x211
2026-12-02 08:37:06 UTC  CROP  P10 P10_c01.jpg scan_box=595,511,1157,597 size=700x107
2026-12-02 08:37:06 UTC  CROP  P10 P10_c02.jpg scan_box=659,626,998,729 size=700x213
2026-12-02 08:37:07 UTC  CROP  P11 P11_c01.jpg scan_box=222,744,572,857 size=700x226
2026-12-02 08:37:07 UTC  CROP  P12 P12_c01.jpg scan_box=791,833,906,920 size=700x530
2026-12-02 08:37:07 UTC  CROP  P13 P13_c01.jpg scan_box=502,938,749,1040 size=700x289
2026-12-02 08:37:07 UTC  CROP  P14 P14_c01.jpg scan_box=258,1057,385,1135 size=700x430
2026-12-02 08:37:08 UTC  CROP  P17 P17_c01.jpg scan_box=1276,1222,1427,1339 size=700x542
2026-12-02 08:37:08 UTC  CROP  P19 P19_c01.jpg scan_box=749,1363,860,1458 size=700x599
2026-12-02 08:37:08 UTC  CROP  P21 P21_c01.jpg scan_box=574,1449,861,1540 size=700x222
2026-12-02 08:37:08 UTC  CROP  P22 P22_c01.jpg scan_box=701,1488,994,1554 size=700x158
2026-12-02 08:37:08 UTC  CROP  P23 P23_c01.jpg scan_box=1162,1482,1265,1584 size=700x693
2026-12-02 08:37:09 UTC  CROP  P28 P28_c01.jpg scan_box=936,1728,1047,1809 size=700x511
2026-12-02 08:37:09 UTC  CROP  P29 P29_c01.jpg scan_box=1044,1726,1117,1792 size=700x633
2026-12-02 08:37:09 UTC  CROP  P30 P30_c01.jpg scan_box=429,1824,715,1900 size=700x186
2026-12-02 08:37:09 UTC  CROP  P31 P31_c01.jpg scan_box=731,1824,820,1885 size=700x480
2026-12-02 08:37:10 UTC  CROP  P36 P36_c01.jpg scan_box=709,2261,959,2344 size=700x232
2026-12-02 08:37:10 UTC  CROP  P36 P36_c02.jpg scan_box=940,2254,1471,2348 size=700x124
2026-12-02 08:37:10 UTC  CROP  P37 P37_c01.jpg scan_box=77,2158,276,2322 size=700x577 on=G05
2026-12-02 08:38:31 UTC  READINGS  places=21 letters=42 seen_sha256=d176267256a92e82f3aea3a6d69faeee56c58264699c7e68c9df5bf5305c1ffd
2026-12-02 08:39:12 UTC  CROP  P30 P30_c02.jpg scan_box=556,1821,701,1899 size=700x377
2026-12-02 08:40:39 UTC  APPLY  places=21 changed=8 page_sha256=675d64225c35af2684b0e6978795dbd754ce8aa012345080ea486b7190566303 answers_sha256=d53df67341d5df0ff8a33f4c12ea1f50e63e6a80cd5008e3348d4883390f9ce2 unknown_commands=0
2026-12-02 08:40:39 UTC  DONE  all conditions hold
2026-12-02 09:01:32 UTC  DONE  all conditions hold
```
