# How the run worked: Q118_05_118_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_05_118_021

Page: cote 118, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:00 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-02 12:26:49 UTC  CROP  P01 P01_c01.jpg scan_box=699,176,950,394 size=700x608
2026-12-02 12:26:49 UTC  CROP  P03 P03_c01.jpg scan_box=1236,279,1651,436 size=700x265
2026-12-02 12:26:49 UTC  CROP  P04 P04_c01.jpg scan_box=1448,376,1522,444 size=700x643
2026-12-02 12:26:49 UTC  CROP  P08 P08_c01.jpg scan_box=1504,484,1693,585 size=700x374
2026-12-02 12:26:50 UTC  CROP  P09 P09_c01.jpg scan_box=586,792,867,1026 size=700x583
2026-12-02 12:26:50 UTC  CROP  P10 P10_c01.jpg scan_box=700,1113,1161,1238 size=700x190
2026-12-02 12:26:50 UTC  CROP  P10 P10_c02.jpg scan_box=695,1207,920,1368 size=700x501 on=G03
2026-12-02 12:26:50 UTC  CROP  P11 P11_c01.jpg scan_box=389,1333,804,1431 size=700x165
2026-12-02 12:26:51 UTC  CROP  P12 P12_c01.jpg scan_box=1131,1255,1521,1534 size=700x501
2026-12-02 12:26:51 UTC  CROP  P13 P13_c01.jpg scan_box=501,1527,844,1764 size=700x484
2026-12-02 12:26:51 UTC  CROP  P14 P14_c01.jpg scan_box=441,1750,982,2073 size=700x418
2026-12-02 12:26:51 UTC  CROP  P16 P16_c01.jpg scan_box=31,394,280,667 size=638x700 on=G01
2026-12-02 12:26:52 UTC  CROP  P17 P17_c01.jpg scan_box=16,615,329,1125 size=430x700 on=G02
2026-12-02 12:26:52 UTC  CROP  P18 P18_c01.jpg scan_box=65,1721,505,1958 size=700x377 on=G04
2026-12-02 12:26:52 UTC  CROP  P18 P18_c02.jpg scan_box=66,1940,444,2387 size=592x700 on=G04
2026-12-02 12:26:52 UTC  CROP  P19 P19_c01.jpg scan_box=377,2196,773,2435 size=700x422 on=G04
2026-12-02 12:26:53 UTC  CROP  P19 P19_c02.jpg scan_box=739,2076,1076,2394 size=700x661 on=G04
2026-12-02 12:29:17 UTC  CROP  P19 P19_c03.jpg scan_box=623,2066,1067,2348 size=700x445 on=G04
2026-12-02 12:29:17 UTC  CROP  P10 P10_c03.jpg scan_box=700,1153,970,1236 size=700x215
2026-12-02 12:30:46 UTC  READINGS  places=14 letters=25 seen_sha256=287f63c0c58b694681f620b3e59aa88421cbed7b900ffe8339f0b26ceefd3542
2026-12-02 12:35:36 UTC  APPLY  places=14 changed=9 page_sha256=681585efb15173bf0858d9acc4a8f25188e3ea88dbc815d4c1b5ba20b42a9c43 answers_sha256=90a4a92eb19fc38dd8105f4eb3345b5583a693b76444ab4e905862ec6c776df7 unknown_commands=0
2026-12-02 12:35:36 UTC  DONE  all conditions hold
2026-12-02 12:57:27 UTC  DONE  all conditions hold
```
