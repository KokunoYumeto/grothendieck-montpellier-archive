# How the run worked: Q27_03_27_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_03_27_016

Page: cote 27, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:32 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=7
2026-12-02 12:48:19 UTC  CROP  P01 P01_c01.jpg scan_box=328,49,415,132 size=700x668
2026-12-02 12:48:20 UTC  CROP  P02 P02_c01.jpg scan_box=1268,83,1384,162 size=700x477
2026-12-02 12:48:20 UTC  CROP  P03 P03_c01.jpg scan_box=1267,223,1432,336 size=700x479
2026-12-02 12:48:20 UTC  CROP  P03 P03_c02.jpg scan_box=1393,228,1658,324 size=700x254
2026-12-02 12:48:21 UTC  CROP  P04 P04_c01.jpg scan_box=855,314,951,388 size=700x540
2026-12-02 12:48:21 UTC  CROP  P05 P05_c01.jpg scan_box=959,300,1097,405 size=700x533
2026-12-02 12:48:21 UTC  CROP  P06 P06_c01.jpg scan_box=1156,304,1365,393 size=700x298
2026-12-02 12:48:21 UTC  CROP  P07 P07_c01.jpg scan_box=1388,315,1607,397 size=700x262
2026-12-02 12:49:13 UTC  READINGS  places=7 letters=13 seen_sha256=67b2eb67b93b143df193ba653ef1f9dd540cc5e176f9c91340e0ee1ffe42e7b9
2026-12-02 12:50:31 UTC  CROP  X01 X01_c01.jpg scan_box=1387,334,1503,393 size=700x356 on=G02
2026-12-02 12:50:31 UTC  CROP  X02 X02_c01.jpg scan_box=1495,326,1609,388 size=700x381 on=G02
2026-12-02 12:51:40 UTC  APPLY  places=7 changed=6 page_sha256=8d8d0885f9a2239c4965372e1bf9aac87530f5b1bd46f7dc291b058c59bf19fd answers_sha256=6a64a2bd9a6f674dcef22f84a831e879eafbe17465d5bfb876454499871f11d0 unknown_commands=0
2026-12-02 12:51:40 UTC  DONE  all conditions hold
2026-12-02 13:11:58 UTC  DONE  all conditions hold
```
