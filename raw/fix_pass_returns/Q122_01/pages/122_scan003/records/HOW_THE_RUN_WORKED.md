# How the run worked: Q122_01_122_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_01_122_003

Page: cote 122, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:06 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=17
2026-12-02 12:56:15 UTC  CROP  P01 P01_c01.jpg scan_box=657,54,769,145 size=700x569
2026-12-02 12:56:15 UTC  CROP  P03 P03_c01.jpg scan_box=289,616,394,664 size=700x320
2026-12-02 12:56:15 UTC  CROP  P06 P06_c01.jpg scan_box=457,1079,640,1175 size=700x367
2026-12-02 12:56:16 UTC  CROP  P06 P06_c02.jpg scan_box=723,1005,948,1061 size=700x174
2026-12-02 12:56:16 UTC  CROP  P07 P07_c01.jpg scan_box=823,1356,986,1420 size=700x275 on=G05
2026-12-02 12:56:16 UTC  CROP  P08 P08_c01.jpg scan_box=799,1492,901,1568 size=700x522
2026-12-02 12:56:17 UTC  CROP  P09 P09_c01.jpg scan_box=411,1616,541,1673 size=700x307
2026-12-02 12:56:17 UTC  CROP  P10 P10_c01.jpg scan_box=1222,1651,1481,1756 size=700x284
2026-12-02 12:56:17 UTC  CROP  P16 P16_c01.jpg scan_box=667,2007,1337,2066 size=700x62
2026-12-02 12:56:18 UTC  CROP  P17 P17_c01.jpg scan_box=412,2065,814,2134 size=700x120
2026-12-02 12:56:18 UTC  CROP  P18 P18_c01.jpg scan_box=853,2064,1466,2135 size=700x81
2026-12-02 12:56:44 UTC  CROP  P19 P19_c01.jpg scan_box=64,1902,297,2108 size=700x619 on=page.jpg
2026-12-02 12:56:44 UTC  CROP  P06 P06_c03.jpg scan_box=454,1004,590,1081 size=700x396
2026-12-02 12:57:50 UTC  READINGS  places=11 letters=20 seen_sha256=fb91ef36db2dc3f0b30c939746ab6d47c07f3766f54063d4266a6c521b67c824
2026-12-02 12:58:40 UTC  CROP  P19 P19_c02.jpg scan_box=1309,885,1641,1150 size=700x559 on=G04
2026-12-02 13:01:14 UTC  APPLY  places=11 changed=6 page_sha256=da9a03c2c4faef8949621e5cd939f676da6682e3e802520c26e341e08cf299b4 answers_sha256=c6266f9fd7dcc3cf1a3bea9378911f74dd5bf375ae2ec2b8bfcc7da55c453b55 unknown_commands=0
2026-12-02 13:01:14 UTC  DONE  all conditions hold
2026-12-02 13:39:36 UTC  DONE  all conditions hold
```
