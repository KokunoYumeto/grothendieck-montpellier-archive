# How the run worked: Q93_06_93_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_06_93_166

Page: cote 93, scan 166. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 6 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:59 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=18
2026-12-02 11:25:50 UTC  CROP  P01 P01_c01.jpg scan_box=1204,50,1276,132 size=615x700
2026-12-02 11:25:50 UTC  CROP  P03 P03_c01.jpg scan_box=944,207,1149,292 size=700x290
2026-12-02 11:25:50 UTC  CROP  P03 P03_c02.jpg scan_box=1149,192,1368,295 size=700x329
2026-12-02 11:25:50 UTC  CROP  P05 P05_c01.jpg scan_box=1335,302,1529,359 size=700x206
2026-12-02 11:25:50 UTC  CROP  P06 P06_c01.jpg scan_box=738,443,861,539 size=700x546
2026-12-02 11:25:51 UTC  CROP  P06 P06_c02.jpg scan_box=930,428,1146,536 size=700x350
2026-12-02 11:25:51 UTC  CROP  P07 P07_c01.jpg scan_box=650,565,742,627 size=700x472
2026-12-02 11:25:51 UTC  CROP  P08 P08_c01.jpg scan_box=994,599,1124,682 size=700x447
2026-12-02 11:25:51 UTC  CROP  P09 P09_c01.jpg scan_box=1243,608,1540,707 size=700x233
2026-12-02 11:25:51 UTC  CROP  P10 P10_c01.jpg scan_box=731,786,951,907 size=700x385
2026-12-02 11:25:51 UTC  CROP  P11 P11_c01.jpg scan_box=641,950,1087,1033 size=700x130
2026-12-02 11:25:52 UTC  CROP  P11 P11_c02.jpg scan_box=805,1014,1389,1112 size=700x117
2026-12-02 11:25:52 UTC  CROP  P12 P12_c01.jpg scan_box=711,1132,934,1236 size=700x326
2026-12-02 11:25:52 UTC  CROP  P13 P13_c01.jpg scan_box=1259,1108,1620,1201 size=700x180
2026-12-02 11:25:52 UTC  CROP  P15 P15_c01.jpg scan_box=366,1320,456,1410 size=700x700
2026-12-02 11:25:52 UTC  CROP  P16 P16_c01.jpg scan_box=716,1344,836,1445 size=700x589
2026-12-02 11:25:52 UTC  CROP  P16 P16_c02.jpg scan_box=897,1350,1370,1467 size=700x173
2026-12-02 11:25:53 UTC  CROP  P17 P17_c01.jpg scan_box=531,1547,723,1645 size=700x357
2026-12-02 11:25:53 UTC  CROP  P17 P17_c02.jpg scan_box=800,1537,1147,1626 size=700x180
2026-12-02 11:25:53 UTC  CROP  P18 P18_c01.jpg scan_box=270,1694,357,1775 size=700x652
2026-12-02 11:25:53 UTC  CROP  P19 P19_c01.jpg scan_box=1207,907,1674,1026 size=700x178 on=G02
2026-12-02 11:25:53 UTC  CROP  P20 P20_c01.jpg scan_box=1284,1590,1674,1780 size=700x341 on=G04
2026-12-02 11:26:52 UTC  READINGS  places=17 letters=34 seen_sha256=bd33b3d7f8e20a5bba1ae637d35fa8ddc456fcd330caf1ad5638c16568459b23
2026-12-02 11:28:11 UTC  CROP  P11 P11_c03.jpg scan_box=1019,944,1078,1030 size=480x700
2026-12-02 11:28:11 UTC  CROP  P19 P19_c02.jpg scan_box=1285,1587,1611,1741 size=700x331 on=G04
2026-12-02 11:28:12 UTC  CROP  P20 P20_c02.jpg scan_box=1374,898,1476,1025 size=562x700 on=G02
2026-12-02 11:29:51 UTC  APPLY  places=17 changed=5 page_sha256=e7cec968f784ccbc6ed874a9e8c60f2c7bd66f025531e6c6858b0673bf317967 answers_sha256=86592792f176c46b8d8d227840d5100604cabbbd75d9f7d092ac08814cc8bfb4 unknown_commands=0
2026-12-02 11:29:51 UTC  DONE  all conditions hold
2026-12-02 12:19:41 UTC  DONE  all conditions hold
2026-12-02 12:20:49 UTC  DONE  all conditions hold
```
