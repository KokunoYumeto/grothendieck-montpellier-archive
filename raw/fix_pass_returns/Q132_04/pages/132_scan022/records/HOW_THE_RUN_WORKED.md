# How the run worked: Q132_04_132_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_04_132_022

Page: cote 132, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:02 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-02 08:57:53 UTC  CROP  P01 P01_c01.jpg scan_box=744,18,975,123 size=700x318
2026-12-02 08:57:54 UTC  CROP  P01 P01_c02.jpg scan_box=730,157,1036,267 size=700x252
2026-12-02 08:57:54 UTC  CROP  P02 P02_c01.jpg scan_box=249,307,342,376 size=700x519
2026-12-02 08:57:54 UTC  CROP  P03 P03_c01.jpg scan_box=307,425,469,577 size=700x657 on=G02
2026-12-02 08:57:54 UTC  CROP  P04 P04_c01.jpg scan_box=481,664,646,740 size=700x322
2026-12-02 08:57:54 UTC  CROP  P06 P06_c01.jpg scan_box=372,779,643,866 size=700x225
2026-12-02 08:57:54 UTC  CROP  P08 P08_c01.jpg scan_box=390,857,479,932 size=700x590 on=G03
2026-12-02 08:57:55 UTC  CROP  P09 P09_c01.jpg scan_box=434,910,844,972 size=700x106
2026-12-02 08:57:55 UTC  CROP  P10 P10_c01.jpg scan_box=571,944,874,1026 size=700x189
2026-12-02 08:57:55 UTC  CROP  P11 P11_c01.jpg scan_box=931,946,1186,1027 size=700x222
2026-12-02 08:57:55 UTC  CROP  P12 P12_c01.jpg scan_box=1311,940,1416,1014 size=700x493
2026-12-02 08:57:55 UTC  CROP  P15 P15_c01.jpg scan_box=1179,1002,1311,1095 size=700x493
2026-12-02 08:57:55 UTC  CROP  P16 P16_c01.jpg scan_box=509,1227,801,1314 size=700x209
2026-12-02 08:57:55 UTC  CROP  P16 P16_c02.jpg scan_box=897,1224,1276,1459 size=700x434
2026-12-02 08:57:56 UTC  CROP  P18 P18_c01.jpg scan_box=0,1051,248,1435 size=452x700 on=page.jpg
2026-12-02 08:57:56 UTC  CROP  P19 P19_c01.jpg scan_box=769,190,1216,395 size=700x321 on=G01
2026-12-02 08:58:57 UTC  READINGS  places=14 letters=28 seen_sha256=ac89c77e1590ef9dcb603bd4ea8f4f6507cd62e1d43d8e7ccc7fe32dc1f0a5da
2026-12-02 08:59:50 UTC  CROP  X01 X01_c01.jpg scan_box=249,947,443,1023 size=700x274 on=G03
2026-12-02 08:59:50 UTC  CROP  P01 P01_c03.jpg scan_box=883,62,1075,127 size=700x237
2026-12-02 09:00:52 UTC  APPLY  places=14 changed=7 page_sha256=7fdebd87b86b8fcdecab39fa85fb73c5b4ad7a69f14956458a750dbaf7891548 answers_sha256=36242c9232a369db1740e3ca2836335ff22a5c3c71bf5e8e49c899983df7d0f5 unknown_commands=0
2026-12-02 09:00:52 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  DONE  all conditions hold
```
