# How the run worked: Q84_03_84_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_03_84_071

Page: cote 84, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:45 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=24
2026-12-02 12:43:56 UTC  CROP  P01 P01_c01.jpg scan_box=452,33,889,176 size=700x229
2026-12-02 12:43:56 UTC  CROP  P02 P02_c01.jpg scan_box=524,365,807,479 size=700x282
2026-12-02 12:43:56 UTC  CROP  P02 P02_c02.jpg scan_box=998,340,1438,477 size=700x218
2026-12-02 12:43:56 UTC  CROP  P03 P03_c01.jpg scan_box=225,494,398,612 size=700x477
2026-12-02 12:43:57 UTC  CROP  P04 P04_c01.jpg scan_box=792,461,1106,622 size=700x359
2026-12-02 12:43:57 UTC  CROP  P06 P06_c01.jpg scan_box=242,719,322,784 size=700x569
2026-12-02 12:43:57 UTC  CROP  P09 P09_c01.jpg scan_box=693,767,919,901 size=700x415
2026-12-02 12:43:58 UTC  CROP  P10 P10_c01.jpg scan_box=1137,754,1370,869 size=700x345
2026-12-02 12:43:58 UTC  CROP  P12 P12_c01.jpg scan_box=795,906,943,982 size=700x359
2026-12-02 12:43:58 UTC  CROP  P15 P15_c01.jpg scan_box=738,1215,1100,1373 size=700x306
2026-12-02 12:43:58 UTC  CROP  P15 P15_c02.jpg scan_box=1226,1196,1425,1314 size=700x415
2026-12-02 12:43:58 UTC  CROP  P17 P17_c01.jpg scan_box=895,1522,1008,1625 size=700x638
2026-12-02 12:43:59 UTC  CROP  P18 P18_c01.jpg scan_box=556,1634,1109,1802 size=700x213
2026-12-02 12:43:59 UTC  CROP  P19 P19_c01.jpg scan_box=233,1815,624,1934 size=700x213 on=G05
2026-12-02 12:43:59 UTC  CROP  P20 P20_c01.jpg scan_box=408,1852,1028,2021 size=700x191 on=G05
2026-12-02 12:43:59 UTC  CROP  P22 P22_c01.jpg scan_box=1183,1808,1671,2020 size=700x304
2026-12-02 12:44:00 UTC  CROP  P23 P23_c01.jpg scan_box=486,2018,1059,2197 size=700x219
2026-12-02 12:44:00 UTC  CROP  P24 P24_c01.jpg scan_box=640,2189,1029,2304 size=700x207
2026-12-02 12:44:00 UTC  CROP  P24 P24_c02.jpg scan_box=1035,2174,1459,2348 size=700x287
2026-12-02 12:44:00 UTC  CROP  P25 P25_c01.jpg scan_box=1009,458,1121,550 size=700x575 on=G02
2026-12-02 12:44:00 UTC  CROP  P26 P26_c01.jpg scan_box=19,329,514,975 size=536x700 on=G02
2026-12-02 12:48:08 UTC  READINGS  places=19 letters=38 seen_sha256=b806d88233c331059964c4a0ef5ccc3627e94de5796d64b11e14496b2a231379
2026-12-02 12:51:16 UTC  CROP  P25 P25_c02.jpg scan_box=117,474,484,900 size=603x700 on=G02
2026-12-02 12:58:54 UTC  APPLY  places=19 changed=15 page_sha256=31456ffd8f8d291f86158ae46f6d41f8f6b4a3a18ab9a1ce4c140fdb5fea44b4 answers_sha256=b60b8563af7908c7db2a41d7d40965ba0116d19c1728cafe90e4fd68d862d023 unknown_commands=0
2026-12-02 12:58:56 UTC  DONE  all conditions hold
2026-12-02 13:00:05 UTC  DONE  all conditions hold
```
