# How the run worked: Q101_05_101_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_05_101_027

Page: cote 101, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:01 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=27
2026-12-02 11:26:36 UTC  CROP  P01 P01_c01.jpg scan_box=496,67,591,139 size=700x531
2026-12-02 11:26:36 UTC  CROP  P02 P02_c01.jpg scan_box=735,146,924,225 size=700x293
2026-12-02 11:26:37 UTC  CROP  P04 P04_c01.jpg scan_box=552,518,711,608 size=700x396
2026-12-02 11:26:37 UTC  CROP  P04 P04_c02.jpg scan_box=983,521,1320,617 size=700x199
2026-12-02 11:26:37 UTC  CROP  P05 P05_c01.jpg scan_box=1224,613,1321,667 size=700x390
2026-12-02 11:26:37 UTC  CROP  P11 P11_c01.jpg scan_box=389,1230,776,1305 size=700x136
2026-12-02 11:26:37 UTC  CROP  P12 P12_c01.jpg scan_box=1414,1232,1702,1325 size=700x226
2026-12-02 11:26:37 UTC  CROP  P13 P13_c01.jpg scan_box=1377,1500,1618,1613 size=700x328
2026-12-02 11:26:38 UTC  CROP  P15 P15_c01.jpg scan_box=393,1637,562,1695 size=700x240
2026-12-02 11:26:38 UTC  CROP  P16 P16_c01.jpg scan_box=696,1573,787,1646 size=700x562
2026-12-02 11:26:38 UTC  CROP  P20 P20_c01.jpg scan_box=957,1966,1501,2043 size=700x99
2026-12-02 11:26:38 UTC  CROP  P21 P21_c01.jpg scan_box=439,2067,751,2141 size=700x166
2026-12-02 11:26:38 UTC  CROP  P22 P22_c01.jpg scan_box=1437,2073,1512,2138 size=700x607
2026-12-02 11:26:38 UTC  CROP  P23 P23_c01.jpg scan_box=1562,2031,1709,2126 size=700x452
2026-12-02 11:26:39 UTC  CROP  P25 P25_c01.jpg scan_box=558,2155,649,2217 size=700x477
2026-12-02 11:26:39 UTC  CROP  P27 P27_c01.jpg scan_box=1574,2166,1708,2231 size=700x340
2026-12-02 11:27:33 UTC  CROP  P16 P16_c02.jpg scan_box=872,1681,1010,1753 size=700x365
2026-12-02 11:28:09 UTC  READINGS  places=15 letters=29 seen_sha256=fdfda36bdda88ed5b38fce80b141fd6abe17ff4272c7c089ad01829d7d7a4a63
2026-12-02 11:29:21 UTC  CROP  P02 P02_c02.jpg scan_box=609,160,780,212 size=700x213
2026-12-02 11:31:29 UTC  APPLY  places=15 changed=4 page_sha256=2467062c68d3f1e19db138e7c8f620ee59a6dec2f78706b3a8c2d1982d5f3e61 answers_sha256=399662995943c46316198c52c8284cffaa1032566bcb65654a37a391d1f15e94 unknown_commands=0
2026-12-02 11:31:29 UTC  DONE  all conditions hold
2026-12-02 12:05:17 UTC  DONE  all conditions hold
```
