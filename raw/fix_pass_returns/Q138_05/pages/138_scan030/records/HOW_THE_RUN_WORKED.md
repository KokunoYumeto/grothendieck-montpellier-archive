# How the run worked: Q138_05_138_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_05_138_030

Page: cote 138, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:49 UTC.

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
| a letter | 3 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:48 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=18
2026-12-02 13:11:19 UTC  CROP  P01 P01_c01.jpg scan_box=634,274,944,351 size=700x174
2026-12-02 13:11:19 UTC  CROP  P02 P02_c01.jpg scan_box=647,447,990,544 size=700x198
2026-12-02 13:11:19 UTC  CROP  P02 P02_c02.jpg scan_box=1052,400,1478,549 size=700x245
2026-12-02 13:11:19 UTC  CROP  P03 P03_c01.jpg scan_box=266,586,399,660 size=700x389
2026-12-02 13:11:19 UTC  CROP  P04 P04_c01.jpg scan_box=761,676,883,766 size=700x516
2026-12-02 13:11:20 UTC  CROP  P06 P06_c01.jpg scan_box=837,768,910,849 size=631x700
2026-12-02 13:11:20 UTC  CROP  P07 P07_c01.jpg scan_box=492,1118,1165,1324 size=700x214
2026-12-02 13:11:20 UTC  CROP  P08 P08_c01.jpg scan_box=996,1358,1626,1467 size=700x121
2026-12-02 13:11:20 UTC  CROP  P09 P09_c01.jpg scan_box=675,1473,1012,1577 size=700x216
2026-12-02 13:11:20 UTC  CROP  P09 P09_c02.jpg scan_box=1011,1473,1431,1697 size=700x373
2026-12-02 13:11:20 UTC  CROP  P10 P10_c01.jpg scan_box=883,1659,1108,1753 size=700x292
2026-12-02 13:11:21 UTC  CROP  P11 P11_c01.jpg scan_box=647,1792,942,1941 size=700x354
2026-12-02 13:11:21 UTC  CROP  P12 P12_c01.jpg scan_box=371,1929,699,2031 size=700x218
2026-12-02 13:11:21 UTC  CROP  P13 P13_c01.jpg scan_box=281,2039,433,2117 size=700x359
2026-12-02 13:11:21 UTC  CROP  P15 P15_c01.jpg scan_box=1078,2033,1261,2100 size=700x256
2026-12-02 13:11:21 UTC  CROP  P19 P19_c01.jpg scan_box=23,1732,323,1912 size=700x420 on=page.jpg
2026-12-02 13:11:22 UTC  CROP  P19 P19_c02.jpg scan_box=55,1884,355,2087 size=700x474 on=page.jpg
2026-12-02 13:11:22 UTC  CROP  P19 P19_c03.jpg scan_box=51,2047,315,2278 size=700x612 on=page.jpg
2026-12-02 13:12:36 UTC  CROP  P19 P19_c04.jpg scan_box=163,1760,387,1948 size=700x588 on=page.jpg
2026-12-02 13:13:08 UTC  READINGS  places=14 letters=27 seen_sha256=b0064687d442db9affb7cb5e91dc53769283bc0435b4244e138d9dfe6f47af0e
2026-12-02 13:16:32 UTC  APPLY  places=14 changed=10 page_sha256=0544432adf4ac5377690497fe761703161d4c1d8cb7eb2f80a5c4e4f81a7629c answers_sha256=392b1a6902e2267ef632a053c7ae538b4ded4ac01ad104889a73676f10b3e195 unknown_commands=0
2026-12-02 13:16:32 UTC  DONE  all conditions hold
2026-12-02 13:17:05 UTC  DONE  all conditions hold
2026-12-02 13:18:49 UTC  DONE  all conditions hold
```
