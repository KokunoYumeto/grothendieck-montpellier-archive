# How the run worked: Q158_10_158_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_10_158_056

Page: cote 158, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:59 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=33
2026-12-02 12:31:15 UTC  CROP  P03 P03_c01.jpg scan_box=1287,612,1380,671 size=700x444
2026-12-02 12:31:15 UTC  CROP  P04 P04_c01.jpg scan_box=1420,690,1504,771 size=700x675
2026-12-02 12:31:15 UTC  CROP  P06 P06_c01.jpg scan_box=659,873,900,974 size=700x293
2026-12-02 12:31:15 UTC  CROP  P07 P07_c01.jpg scan_box=1112,964,1220,1081 size=646x700
2026-12-02 12:31:16 UTC  CROP  P08 P08_c01.jpg scan_box=379,1064,571,1149 size=700x310
2026-12-02 12:31:16 UTC  CROP  P09 P09_c01.jpg scan_box=1026,1060,1260,1141 size=700x242
2026-12-02 12:31:16 UTC  CROP  P13 P13_c01.jpg scan_box=729,1433,890,1518 size=700x370
2026-12-02 12:31:16 UTC  CROP  P14 P14_c01.jpg scan_box=1101,1393,1397,1514 size=700x286
2026-12-02 12:31:16 UTC  CROP  P19 P19_c01.jpg scan_box=272,1724,448,1835 size=700x441
2026-12-02 12:31:17 UTC  CROP  P23 P23_c01.jpg scan_box=1432,1793,1593,1870 size=700x335
2026-12-02 12:31:17 UTC  CROP  P26 P26_c01.jpg scan_box=1313,1872,1620,2029 size=700x358
2026-12-02 12:31:17 UTC  CROP  P31 P31_c01.jpg scan_box=879,2192,972,2301 size=597x700
2026-12-02 12:31:17 UTC  CROP  P33 P33_c01.jpg scan_box=623,2281,723,2344 size=700x441
2026-12-02 12:31:17 UTC  CROP  P35 P35_c01.jpg scan_box=24,1722,628,2338 size=686x700 on=G04
2026-12-02 12:31:18 UTC  CROP  P35 P35_c02.jpg scan_box=546,1463,1192,1959 size=700x537 on=G04
2026-12-02 12:33:36 UTC  READINGS  places=18 letters=35 seen_sha256=897598367f7b0720d6e03c31fb82c3778cdf6a1f319b6236adff407e70a53be6
2026-12-02 12:35:00 UTC  CROP  P06 P06_c02.jpg scan_box=1291,852,1672,953 size=700x186
2026-12-02 12:35:01 UTC  CROP  P33 P33_c02.jpg scan_box=734,2286,906,2356 size=700x285
2026-12-02 12:36:39 UTC  CROP  P18 P18_c01.jpg scan_box=1182,1573,1363,1668 size=700x367 on=G04
2026-12-02 12:36:40 UTC  CROP  P20 P20_c01.jpg scan_box=1400,1666,1590,1767 size=700x372
2026-12-02 12:36:40 UTC  CROP  P35 P35_c03.jpg scan_box=260,1729,758,2121 size=700x551 on=G04
2026-12-02 12:40:14 UTC  APPLY  places=18 changed=12 page_sha256=4f22b74d62bd9575d7e6afbe56f78aaad81932852729f96d775cc428af115e33 answers_sha256=d230f649166e8941f1412dd5aa9a08cca9860726cc94a2103bae34ca52d16d97 unknown_commands=0
2026-12-02 12:40:15 UTC  DONE  all conditions hold
2026-12-02 13:04:05 UTC  DONE  all conditions hold
```
