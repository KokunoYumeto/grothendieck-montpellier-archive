# How the run worked: Q51_03_51_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_03_51_013

Page: cote 51, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:27:36 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-02 11:28:56 UTC  CROP  P01 P01_c01.jpg scan_box=736,211,1017,275 size=700x159
2026-12-02 11:28:56 UTC  CROP  P03 P03_c01.jpg scan_box=780,396,867,488 size=662x700
2026-12-02 11:28:56 UTC  CROP  P04 P04_c01.jpg scan_box=1212,399,1426,494 size=700x311
2026-12-02 11:28:57 UTC  CROP  P06 P06_c01.jpg scan_box=605,1145,909,1212 size=700x154
2026-12-02 11:28:57 UTC  CROP  P07 P07_c01.jpg scan_box=1086,1134,1437,1222 size=700x175
2026-12-02 11:28:57 UTC  CROP  P08 P08_c01.jpg scan_box=962,1238,1042,1306 size=700x595 on=G03
2026-12-02 11:28:57 UTC  CROP  P09 P09_c01.jpg scan_box=1032,1197,1653,1400 size=700x229 on=G03
2026-12-02 11:28:58 UTC  CROP  P11 P11_c01.jpg scan_box=41,1202,389,1708 size=481x700 on=page.jpg
2026-12-02 11:28:58 UTC  CROP  P11 P11_c02.jpg scan_box=15,1586,602,2142 size=700x663 on=page.jpg
2026-12-02 11:28:58 UTC  CROP  P12 P12_c01.jpg scan_box=535,1994,777,2062 size=700x197
2026-12-02 11:28:58 UTC  CROP  P13 P13_c01.jpg scan_box=1213,2061,1538,2136 size=700x162
2026-12-02 11:28:59 UTC  CROP  P14 P14_c01.jpg scan_box=15,1335,446,1856 size=579x700 on=page.jpg
2026-12-02 11:30:15 UTC  READINGS  places=11 letters=22 seen_sha256=72cf4e68487fdcdfc8975ffedcdeb56d80402c86e28333eef7eb7d0bdde0908b
2026-12-02 11:32:24 UTC  CROP  P11 P11_c03.jpg scan_box=15,1905,183,2058 size=700x638 on=page.jpg
2026-12-02 11:33:45 UTC  APPLY  places=11 changed=5 page_sha256=5dff27161528dbaa68ef25064b746f8d43863f6af84a8e5e042a49dd1ba70553 answers_sha256=2b73723273b0dca03b5f9d9d18067106732fe44479700a4aee137c02fc0b7ca9 unknown_commands=0
2026-12-02 11:33:46 UTC  DONE  all conditions hold
2026-12-02 12:05:25 UTC  DONE  all conditions hold
```
