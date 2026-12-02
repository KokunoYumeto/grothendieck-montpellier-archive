# How the run worked: Q60_07_60_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_07_60_039

Page: cote 60, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: P03 (none (G01 x1.00)).

## The log

```
2026-12-02 12:27:33 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=19
2026-12-02 12:29:43 UTC  CROP  P01 P01_c01.jpg scan_box=222,133,412,225 size=700x339
2026-12-02 12:29:44 UTC  CROP  P02 P02_c01.jpg scan_box=521,308,802,396 size=700x219
2026-12-02 12:29:44 UTC  CROP  P04 P04_c01.jpg scan_box=1001,545,1427,679 size=700x220 on=G02
2026-12-02 12:29:45 UTC  CROP  P05 P05_c01.jpg scan_box=1370,599,1599,695 size=700x293
2026-12-02 12:29:45 UTC  CROP  P06 P06_c01.jpg scan_box=440,820,670,893 size=700x222 on=G03
2026-12-02 12:29:45 UTC  CROP  P07 P07_c01.jpg scan_box=786,1053,1082,1125 size=700x170
2026-12-02 12:29:46 UTC  CROP  P09 P09_c01.jpg scan_box=1391,1093,1638,1226 size=700x377
2026-12-02 12:29:46 UTC  CROP  P10 P10_c01.jpg scan_box=495,1247,1219,1335 size=700x85 on=page.jpg
2026-12-02 12:29:46 UTC  CROP  P11 P11_c01.jpg scan_box=259,1494,344,1542 size=700x395
2026-12-02 12:29:47 UTC  CROP  P14 P14_c01.jpg scan_box=265,1694,922,1775 size=700x86
2026-12-02 12:29:47 UTC  CROP  P15 P15_c01.jpg scan_box=592,1801,1033,1884 size=700x132
2026-12-02 12:29:47 UTC  CROP  P16 P16_c01.jpg scan_box=1310,1874,1590,1964 size=700x225
2026-12-02 12:29:47 UTC  CROP  P17 P17_c01.jpg scan_box=287,2001,381,2081 size=700x596
2026-12-02 12:29:48 UTC  CROP  P19 P19_c01.jpg scan_box=1295,1955,1467,2056 size=700x411
2026-12-02 12:29:48 UTC  CROP  P20 P20_c01.jpg scan_box=723,18,1216,185 size=700x237 on=G01
2026-12-02 12:29:48 UTC  CROP  P20 P20_c02.jpg scan_box=1174,21,1651,189 size=700x247 on=G01
2026-12-02 12:32:02 UTC  CROP  P01 P01_c02.jpg scan_box=650,151,943,243 size=700x220
2026-12-02 12:32:02 UTC  CROP  P09 P09_c02.jpg scan_box=214,1196,615,1279 size=700x145
2026-12-02 12:32:02 UTC  CROP  P14 P14_c02.jpg scan_box=931,1586,1441,1770 size=700x253
2026-12-02 12:32:02 UTC  CROP  X01 X01_c01.jpg scan_box=597,1809,743,1892 size=700x398 on=G05
2026-12-02 12:33:18 UTC  READINGS  places=17 letters=33 seen_sha256=1b91db64557a76f27b44b7cd40d61822574e682e445d87da6cd66ef8ad263025
2026-12-02 12:37:12 UTC  APPLY  places=17 changed=11 page_sha256=014f569341b84e2b8c7ce86054a06bc3496186afca5f12be407fb8c9cc1b6f60 answers_sha256=03e2d3fa13c9d240175706eca57dc94f9d663f7ac9d046d3b82587bd9e7deec1 unknown_commands=0
2026-12-02 12:37:13 UTC  DONE  all conditions hold
2026-12-02 12:49:25 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
