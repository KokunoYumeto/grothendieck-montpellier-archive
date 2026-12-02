# How the run worked: Q19_09_19_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_09_19_048

Page: cote 19, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:56 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=32
2026-12-02 11:42:31 UTC  CROP  P01 P01_c01.jpg scan_box=450,86,588,147 size=700x309
2026-12-02 11:42:31 UTC  CROP  P03 P03_c01.jpg scan_box=1039,161,1196,232 size=700x317
2026-12-02 11:42:31 UTC  CROP  P04 P04_c01.jpg scan_box=282,263,642,331 size=700x132
2026-12-02 11:42:32 UTC  CROP  P05 P05_c01.jpg scan_box=594,270,757,407 size=700x588
2026-12-02 11:42:32 UTC  CROP  P06 P06_c01.jpg scan_box=976,275,1189,348 size=700x240
2026-12-02 11:42:32 UTC  CROP  P08 P08_c01.jpg scan_box=603,394,976,476 size=700x154
2026-12-02 11:42:32 UTC  CROP  P12 P12_c01.jpg scan_box=547,942,982,1100 size=700x254
2026-12-02 11:42:32 UTC  CROP  P15 P15_c01.jpg scan_box=468,1216,766,1294 size=700x183
2026-12-02 11:42:32 UTC  CROP  P17 P17_c01.jpg scan_box=548,1377,818,1456 size=700x205
2026-12-02 11:42:33 UTC  CROP  P21 P21_c01.jpg scan_box=1355,1438,1664,1515 size=700x174
2026-12-02 11:42:33 UTC  CROP  P22 P22_c01.jpg scan_box=568,1465,1012,1553 size=700x139
2026-12-02 11:42:33 UTC  CROP  P24 P24_c01.jpg scan_box=1213,1565,1414,1641 size=700x265
2026-12-02 11:42:33 UTC  CROP  P25 P25_c01.jpg scan_box=529,1636,1195,1720 size=700x88
2026-12-02 11:42:34 UTC  CROP  P29 P29_c01.jpg scan_box=945,1797,1043,1876 size=700x564
2026-12-02 11:42:34 UTC  CROP  P33 P33_c01.jpg scan_box=1101,1855,1535,1953 size=700x158
2026-12-02 11:42:34 UTC  CROP  P34 P34_c01.jpg scan_box=22,1142,312,1618 size=426x700 on=page.jpg
2026-12-02 11:43:44 UTC  CROP  P34 P34_c02.jpg scan_box=30,1366,293,1595 size=700x610 on=page.jpg
2026-12-02 11:44:20 UTC  READINGS  places=16 letters=32 seen_sha256=d15131dea8ff76eb802faaf3df3b73f0229d448e9f9c55a82bec5bf99146f104
2026-12-02 11:45:09 UTC  CROP  P33 P33_c02.jpg scan_box=635,1957,1068,2032 size=700x121
2026-12-02 11:46:49 UTC  APPLY  places=16 changed=2 page_sha256=4be385354c449a8bd06872b8cf5049a09a4510b67c45998f278f193d3bf29388 answers_sha256=384ef08abdb80a3958aa0b8fe2c48f72a086229a74ff9634eb4241302d8544da unknown_commands=0
2026-12-02 11:46:50 UTC  DONE  all conditions hold
2026-12-02 12:10:27 UTC  DONE  all conditions hold
```
