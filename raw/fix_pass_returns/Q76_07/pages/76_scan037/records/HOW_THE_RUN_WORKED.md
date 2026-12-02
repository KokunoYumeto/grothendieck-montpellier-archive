# How the run worked: Q76_07_76_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_07_76_037

Page: cote 76, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:47 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=22
2026-12-02 11:48:04 UTC  CROP  P01 P01_c01.jpg scan_box=609,145,786,237 size=700x364
2026-12-02 11:48:04 UTC  CROP  P01 P01_c02.jpg scan_box=1059,151,1405,233 size=700x166
2026-12-02 11:48:04 UTC  CROP  P02 P02_c01.jpg scan_box=584,445,1017,654 size=700x338
2026-12-02 11:48:04 UTC  CROP  P04 P04_c01.jpg scan_box=847,685,1112,756 size=700x188
2026-12-02 11:48:04 UTC  CROP  P05 P05_c01.jpg scan_box=381,770,972,856 size=700x102
2026-12-02 11:48:05 UTC  CROP  P06 P06_c01.jpg scan_box=1033,853,1302,917 size=700x167 on=G02
2026-12-02 11:48:05 UTC  CROP  P08 P08_c01.jpg scan_box=697,1083,897,1177 size=700x329
2026-12-02 11:48:05 UTC  CROP  P10 P10_c01.jpg scan_box=1050,1106,1175,1182 size=700x426
2026-12-02 11:48:05 UTC  CROP  P11 P11_c01.jpg scan_box=946,1175,1367,1270 size=700x158
2026-12-02 11:48:05 UTC  CROP  P13 P13_c01.jpg scan_box=314,1278,676,1381 size=700x199
2026-12-02 11:48:05 UTC  CROP  P16 P16_c01.jpg scan_box=1004,1355,1614,1502 size=700x169
2026-12-02 11:48:06 UTC  CROP  P16 P16_c02.jpg scan_box=1190,1493,1636,1583 size=700x141
2026-12-02 11:48:06 UTC  CROP  P17 P17_c01.jpg scan_box=590,1656,1117,1811 size=700x206
2026-12-02 11:48:06 UTC  CROP  P18 P18_c01.jpg scan_box=626,1773,1115,1856 size=700x119
2026-12-02 11:48:06 UTC  CROP  P19 P19_c01.jpg scan_box=739,1848,1282,1971 size=700x159
2026-12-02 11:48:06 UTC  CROP  P20 P20_c01.jpg scan_box=1437,1906,1508,1973 size=700x661
2026-12-02 11:48:07 UTC  CROP  P21 P21_c01.jpg scan_box=1360,1961,1504,2017 size=700x272
2026-12-02 11:48:07 UTC  CROP  P22 P22_c01.jpg scan_box=441,2146,952,2345 size=700x273
2026-12-02 11:48:07 UTC  CROP  P22 P22_c02.jpg scan_box=936,2155,1546,2334 size=700x205
2026-12-02 11:48:07 UTC  CROP  P23 P23_c01.jpg scan_box=39,858,406,1285 size=602x700 on=G03
2026-12-02 11:48:07 UTC  CROP  P23 P23_c02.jpg scan_box=26,1098,421,1589 size=563x700 on=G04
2026-12-02 11:49:43 UTC  CROP  P18 P18_c02.jpg scan_box=37,1842,326,2001 size=700x385 on=G06
2026-12-02 11:50:33 UTC  READINGS  places=17 letters=34 seen_sha256=620ea0edafa9ed3b4fb6e66001f8a1d7280d4b956cb0c1402418679bab1d3042
2026-12-02 11:52:04 UTC  CROP  P11 P11_c02.jpg scan_box=1486,1098,1661,1199 size=700x404 on=G04
2026-12-02 11:52:04 UTC  CROP  P19 P19_c02.jpg scan_box=748,1844,864,1915 size=700x428
2026-12-02 11:53:49 UTC  APPLY  places=17 changed=5 page_sha256=ddd6fa97f063447249e791937484b1a0f53cd61ab247b55bca3f270e999ccd07 answers_sha256=8c81d3977bed5d4f91a6636fd1aa0aaa76573bdea5401d82b44f8f21f6b13825 unknown_commands=0
2026-12-02 11:53:50 UTC  DONE  all conditions hold
2026-12-02 12:20:36 UTC  DONE  all conditions hold
```
