# How the run worked: Q87_04_87_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_04_87_022

Page: cote 87, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:26 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-02 12:33:56 UTC  CROP  P01 P01_c01.jpg scan_box=1031,25,1198,98 size=700x306
2026-12-02 12:33:56 UTC  CROP  P03 P03_c01.jpg scan_box=379,266,623,386 size=700x344
2026-12-02 12:33:56 UTC  CROP  P03 P03_c02.jpg scan_box=673,281,839,386 size=700x443
2026-12-02 12:33:56 UTC  CROP  P04 P04_c01.jpg scan_box=793,629,1228,724 size=700x153
2026-12-02 12:33:56 UTC  CROP  P05 P05_c01.jpg scan_box=260,858,376,960 size=700x616
2026-12-02 12:33:57 UTC  CROP  P06 P06_c01.jpg scan_box=299,1302,580,1413 size=700x277
2026-12-02 12:33:57 UTC  CROP  P08 P08_c01.jpg scan_box=905,1609,1341,1740 size=700x210
2026-12-02 12:33:57 UTC  CROP  P08 P08_c02.jpg scan_box=1338,1613,1647,1741 size=700x290
2026-12-02 12:33:57 UTC  CROP  P09 P09_c01.jpg scan_box=365,1873,776,1970 size=700x165
2026-12-02 12:33:57 UTC  CROP  P10 P10_c01.jpg scan_box=798,2005,1151,2178 size=700x343
2026-12-02 12:33:58 UTC  CROP  P11 P11_c01.jpg scan_box=0,805,343,1256 size=532x700 on=page.jpg
2026-12-02 12:33:58 UTC  CROP  P12 P12_c01.jpg scan_box=32,2005,592,2156 size=700x189 on=G04
2026-12-02 12:33:58 UTC  CROP  P13 P13_c01.jpg scan_box=1238,1963,1651,2172 size=700x354 on=G04
2026-12-02 12:33:58 UTC  CROP  P13 P13_c02.jpg scan_box=1244,2099,1651,2201 size=700x175 on=G04
2026-12-02 12:35:45 UTC  READINGS  places=12 letters=24 seen_sha256=045b98b6aeeec8ce3aa5430a0ecf641cc440895a43b96eddd7a72fdf8891e180
2026-12-02 12:37:13 UTC  CROP  P08 P08_c03.jpg scan_box=363,1617,763,1731 size=700x200
2026-12-02 12:37:13 UTC  CROP  P09 P09_c02.jpg scan_box=864,1900,1182,1983 size=700x183
2026-12-02 12:38:44 UTC  APPLY  places=12 changed=5 page_sha256=b092bcd98c447607dcfdac56bbd658436abd111eb7cd47577e02d4b30fa65f75 answers_sha256=43da1be3717bb2c1c3b6490d448ea3d274067170171aff7fd2171c1ef7b2e29d unknown_commands=0
2026-12-02 12:38:44 UTC  DONE  all conditions hold
2026-12-02 13:11:07 UTC  DONE  all conditions hold
```
