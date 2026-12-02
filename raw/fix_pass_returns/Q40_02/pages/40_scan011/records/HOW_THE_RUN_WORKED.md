# How the run worked: Q40_02_40_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_02_40_011

Page: cote 40, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:10 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-02 12:05:48 UTC  CROP  P01 P01_c01.jpg scan_box=611,85,704,153 size=700x512
2026-12-02 12:05:48 UTC  CROP  P02 P02_c01.jpg scan_box=722,169,863,242 size=700x362
2026-12-02 12:05:48 UTC  CROP  P03 P03_c01.jpg scan_box=305,266,513,344 size=700x262
2026-12-02 12:05:48 UTC  CROP  P05 P05_c01.jpg scan_box=969,381,1051,458 size=700x657
2026-12-02 12:05:48 UTC  CROP  P08 P08_c01.jpg scan_box=1227,730,1627,795 size=700x114
2026-12-02 12:05:48 UTC  CROP  P09 P09_c01.jpg scan_box=584,939,710,1032 size=700x517
2026-12-02 12:05:49 UTC  CROP  P09 P09_c02.jpg scan_box=1294,944,1442,1024 size=700x378
2026-12-02 12:05:49 UTC  CROP  P10 P10_c01.jpg scan_box=990,1293,1154,1386 size=700x397
2026-12-02 12:05:49 UTC  CROP  P10 P10_c02.jpg scan_box=542,1385,783,1455 size=700x203
2026-12-02 12:05:49 UTC  CROP  P11 P11_c01.jpg scan_box=1057,1468,1218,1547 size=700x343
2026-12-02 12:05:49 UTC  CROP  P13 P13_c01.jpg scan_box=1399,1722,1664,1813 size=700x240
2026-12-02 12:05:50 UTC  CROP  P14 P14_c01.jpg scan_box=756,2024,906,2101 size=700x359
2026-12-02 12:07:43 UTC  READINGS  places=11 letters=21 seen_sha256=ae6fc730e626cf65dfd8148f59d12765ff83cd759709161c546e15d5cc51d264
2026-12-02 12:09:28 UTC  CROP  P09 P09_c03.jpg scan_box=607,937,657,1003 size=530x700
2026-12-02 12:09:28 UTC  CROP  X01 X01_c01.jpg scan_box=333,723,467,804 size=700x423 on=G02
2026-12-02 12:12:05 UTC  APPLY  places=11 changed=7 page_sha256=dab8df424b977a98af9ec820c534337a1d2af4116c41849cc3df1ea2640d744f answers_sha256=b0ec375aa246010752d99ce9989c229f3e7d7937d7bdcd1a5862229672535b5b unknown_commands=0
2026-12-02 12:12:05 UTC  DONE  all conditions hold
2026-12-02 12:22:28 UTC  DONE  all conditions hold
```
