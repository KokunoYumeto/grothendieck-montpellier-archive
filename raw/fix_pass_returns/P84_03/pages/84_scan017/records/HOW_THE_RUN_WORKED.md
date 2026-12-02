# How the run worked: P84_03_84_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_03_84_017

Page: cote 84, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 08:43:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:43 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=29
2026-12-02 08:12:40 UTC  CROP  P01 P01_c01.jpg scan_box=528,56,674,150 size=700x451
2026-12-02 08:12:40 UTC  CROP  P02 P02_c01.jpg scan_box=714,143,1061,261 size=700x238
2026-12-02 08:12:40 UTC  CROP  P03 P03_c01.jpg scan_box=459,276,602,375 size=700x485
2026-12-02 08:12:40 UTC  CROP  P03 P03_c02.jpg scan_box=925,237,1148,342 size=700x330
2026-12-02 08:12:40 UTC  CROP  P03 P03_c03.jpg scan_box=1362,249,1490,339 size=700x492
2026-12-02 08:12:40 UTC  CROP  P04 P04_c01.jpg scan_box=224,411,718,504 size=700x132
2026-12-02 08:12:41 UTC  CROP  P06 P06_c01.jpg scan_box=856,584,938,647 size=700x538
2026-12-02 08:12:41 UTC  CROP  P06 P06_c02.jpg scan_box=1165,561,1275,632 size=700x452
2026-12-02 08:12:41 UTC  CROP  P07 P07_c01.jpg scan_box=374,792,696,880 size=700x191
2026-12-02 08:12:41 UTC  CROP  P09 P09_c01.jpg scan_box=1308,760,1641,843 size=700x174
2026-12-02 08:12:41 UTC  CROP  P10 P10_c01.jpg scan_box=1057,893,1307,993 size=700x280
2026-12-02 08:12:41 UTC  CROP  P12 P12_c01.jpg scan_box=539,1282,751,1350 size=700x225
2026-12-02 08:12:41 UTC  CROP  P13 P13_c01.jpg scan_box=846,1315,950,1396 size=700x545
2026-12-02 08:12:42 UTC  CROP  P15 P15_c01.jpg scan_box=474,1417,805,1510 size=700x197
2026-12-02 08:12:42 UTC  CROP  P17 P17_c01.jpg scan_box=630,1487,838,1576 size=700x300
2026-12-02 08:12:42 UTC  CROP  P18 P18_c01.jpg scan_box=1192,1560,1305,1653 size=700x576
2026-12-02 08:12:42 UTC  CROP  P21 P21_c01.jpg scan_box=812,1670,1048,1751 size=700x240 on=G04
2026-12-02 08:12:42 UTC  CROP  P22 P22_c01.jpg scan_box=775,1735,971,1806 size=700x254 on=G04
2026-12-02 08:12:42 UTC  CROP  P23 P23_c01.jpg scan_box=213,1819,685,1914 size=700x141 on=G04
2026-12-02 08:12:43 UTC  CROP  P24 P24_c01.jpg scan_box=378,1884,437,1957 size=566x700 on=G04
2026-12-02 08:12:43 UTC  CROP  P26 P26_c01.jpg scan_box=274,1966,620,2074 size=700x218
2026-12-02 08:12:43 UTC  CROP  P27 P27_c01.jpg scan_box=868,1902,1209,1975 size=700x150
2026-12-02 08:12:43 UTC  CROP  P28 P28_c01.jpg scan_box=1226,1874,1521,1959 size=700x202
2026-12-02 08:12:43 UTC  CROP  P28 P28_c02.jpg scan_box=275,2082,450,2164 size=700x328
2026-12-02 08:14:29 UTC  READINGS  places=23 letters=45 seen_sha256=600f0fcc002988447a3ab04ce85582a6594d53a471182bd0eea170ab2bbd0448
2026-12-02 08:16:35 UTC  CROP  P03 P03_c04.jpg scan_box=1235,262,1416,347 size=700x329
2026-12-02 08:16:35 UTC  CROP  P21 P21_c02.jpg scan_box=829,1672,946,1743 size=700x425 on=G04
2026-12-02 08:16:35 UTC  CROP  P22 P22_c02.jpg scan_box=782,1736,900,1797 size=700x362 on=G04
2026-12-02 08:18:14 UTC  APPLY  places=23 changed=10 page_sha256=f066f741cb0f0ed5660505e8f8cd8bcbdd1f765a47f8d17a823c0fdeb616a5b1 answers_sha256=f1d1f1cb655955b20972d9a24bcdc48a1fcff9f3b9ed1eeaaf013f94347006e0 unknown_commands=0
2026-12-02 08:18:14 UTC  DONE  all conditions hold
2026-12-02 08:38:59 UTC  DONE  all conditions hold
2026-12-02 08:41:43 UTC  DONE  all conditions hold
2026-12-02 08:43:26 UTC  DONE  all conditions hold
```
