# How the run worked: Q50_01_50_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_01_50_005

Page: cote 50, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:36 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=7
2026-12-02 11:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=24,392,117,488 size=678x700 on=page.jpg
2026-12-02 11:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=403,381,668,559 size=700x470
2026-12-02 11:49:50 UTC  CROP  P02 P02_c02.jpg scan_box=764,453,860,562 size=617x700
2026-12-02 11:49:50 UTC  CROP  P02 P02_c03.jpg scan_box=886,426,1153,600 size=700x456
2026-12-02 11:49:50 UTC  CROP  P03 P03_c01.jpg scan_box=1285,540,1616,630 size=700x190
2026-12-02 11:49:51 UTC  CROP  P04 P04_c01.jpg scan_box=954,679,1148,743 size=700x231 on=G02
2026-12-02 11:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=728,1068,1005,1262 size=700x490
2026-12-02 11:49:51 UTC  CROP  P05 P05_c02.jpg scan_box=878,968,1154,1062 size=700x238
2026-12-02 11:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=948,1320,1144,1396 size=700x271
2026-12-02 11:49:51 UTC  CROP  P06 P06_c02.jpg scan_box=503,1228,768,1331 size=700x272
2026-12-02 11:49:52 UTC  CROP  P08 P08_c01.jpg scan_box=1111,1447,1252,1513 size=700x328
2026-12-02 11:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=1096,1510,1280,1585 size=700x285
2026-12-02 11:50:53 UTC  CROP  P01 P01_c02.jpg scan_box=322,215,396,294 size=656x700 on=G01
2026-12-02 11:51:27 UTC  READINGS  places=10 letters=19 seen_sha256=a1516227aa5fe61a675f15b9a009f116ea4d20f8aad5de319c753eff37335aeb
2026-12-02 11:53:54 UTC  APPLY  places=10 changed=3 page_sha256=aa348cd8df865d1d4a204a65efee05e6ce22c993dea99b8ad23c0b8ed0bb477a answers_sha256=c27d5f598f925112dd0fe6cd6b41db4ae0413b40fdb952c6582c3b9b1c85f024 unknown_commands=1
2026-12-02 11:53:54 UTC  DONE  all conditions hold
2026-12-02 11:55:46 UTC  DONE  all conditions hold
2026-12-02 12:21:35 UTC  DONE  all conditions hold
```
