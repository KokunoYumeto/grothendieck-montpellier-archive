# How the run worked: Q157x3_17_157-3_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_17_157-3_086

Page: cote 157-3, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 18:40:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:28:19 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=16
2026-12-03 18:29:31 UTC  CROP  P01 P01_c01.jpg scan_box=1311,121,1403,200 size=700x601
2026-12-03 18:29:32 UTC  CROP  P02 P02_c01.jpg scan_box=1291,189,1390,249 size=700x424
2026-12-03 18:29:32 UTC  CROP  P03 P03_c01.jpg scan_box=1491,183,1637,265 size=700x393
2026-12-03 18:29:32 UTC  CROP  P04 P04_c01.jpg scan_box=525,595,803,696 size=700x254
2026-12-03 18:29:33 UTC  CROP  P04 P04_c02.jpg scan_box=1416,521,1620,625 size=700x357
2026-12-03 18:29:33 UTC  CROP  P05 P05_c01.jpg scan_box=438,967,550,1060 size=700x581
2026-12-03 18:29:34 UTC  CROP  P05 P05_c02.jpg scan_box=568,946,808,1161 size=700x627
2026-12-03 18:29:34 UTC  CROP  P06 P06_c01.jpg scan_box=591,1175,754,1256 size=700x348
2026-12-03 18:29:34 UTC  CROP  P08 P08_c01.jpg scan_box=1304,1107,1447,1203 size=700x470
2026-12-03 18:29:35 UTC  CROP  X01 X01_c01.jpg scan_box=948,387,1198,480 size=700x260 on=G02
2026-12-03 18:30:46 UTC  READINGS  places=7 letters=7 seen_sha256=3552a76fae31dd12a86648df5cc3028491d38534b2da7063459c57edc15e1483
2026-12-03 18:33:00 UTC  CROP  P10 P10_c01.jpg scan_box=686,1384,872,1468 size=700x316 on=G04
2026-12-03 18:34:04 UTC  CROP  X02 X02_c01.jpg scan_box=841,752,1008,837 size=700x356 on=G02
2026-12-03 18:40:21 UTC  APPLY  places=7 changed=7 page_sha256=7d367e6a3c983a65d6d65b9e7e69686099ddcc8878c4d3bbe7d8a6895adb0ff4 answers_sha256=3fc6ebdd72c2fba400a06c433b7020700186262bd296530c2a6b2113bb32689f unknown_commands=0
2026-12-03 18:40:21 UTC  DONE  all conditions hold
2026-12-03 18:40:49 UTC  DONE  all conditions hold
```
