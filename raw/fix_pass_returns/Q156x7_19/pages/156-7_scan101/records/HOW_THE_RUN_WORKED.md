# How the run worked: Q156x7_19_156-7_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_19_156-7_101

Page: cote 156-7, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 19:32:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:26:28 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=35
2026-12-03 19:27:31 UTC  CROP  P02 P02_c01.jpg scan_box=575,72,885,153 size=700x183
2026-12-03 19:27:31 UTC  CROP  P05 P05_c01.jpg scan_box=274,189,473,272 size=700x292
2026-12-03 19:27:31 UTC  CROP  P06 P06_c01.jpg scan_box=569,190,940,272 size=700x155
2026-12-03 19:27:32 UTC  CROP  P07 P07_c01.jpg scan_box=331,267,601,342 size=700x194
2026-12-03 19:27:32 UTC  CROP  P07 P07_c02.jpg scan_box=1215,297,1424,371 size=700x248
2026-12-03 19:27:32 UTC  CROP  P08 P08_c01.jpg scan_box=258,566,432,661 size=700x382
2026-12-03 19:27:32 UTC  CROP  P10 P10_c01.jpg scan_box=690,644,967,756 size=700x283
2026-12-03 19:27:32 UTC  CROP  P11 P11_c01.jpg scan_box=266,765,434,855 size=700x375
2026-12-03 19:27:32 UTC  CROP  P17 P17_c01.jpg scan_box=1152,732,1345,837 size=700x381
2026-12-03 19:27:32 UTC  CROP  P18 P18_c01.jpg scan_box=1414,757,1578,816 size=700x252
2026-12-03 19:27:33 UTC  CROP  P19 P19_c01.jpg scan_box=266,871,657,960 size=700x159
2026-12-03 19:27:33 UTC  CROP  P20 P20_c01.jpg scan_box=803,854,1001,940 size=700x304
2026-12-03 19:27:33 UTC  CROP  P22 P22_c01.jpg scan_box=733,930,964,1012 size=700x248
2026-12-03 19:27:33 UTC  CROP  P23 P23_c01.jpg scan_box=500,1017,607,1108 size=700x595
2026-12-03 19:27:33 UTC  CROP  P24 P24_c01.jpg scan_box=265,1010,747,1453 size=700x643
2026-12-03 19:27:33 UTC  CROP  P24 P24_c02.jpg scan_box=877,994,1372,1114 size=700x170
2026-12-03 19:27:33 UTC  CROP  P24 P24_c03.jpg scan_box=874,1189,1448,1376 size=700x228
2026-12-03 19:27:33 UTC  CROP  P26 P26_c01.jpg scan_box=889,1417,1453,1557 size=700x174
2026-12-03 19:27:34 UTC  CROP  P28 P28_c01.jpg scan_box=238,1608,793,1701 size=700x117
2026-12-03 19:27:34 UTC  CROP  P32 P32_c01.jpg scan_box=235,1697,738,1791 size=700x131
2026-12-03 19:27:34 UTC  CROP  P33 P33_c01.jpg scan_box=796,2167,1028,2319 size=700x459 on=page.jpg
2026-12-03 19:27:34 UTC  CROP  P34 P34_c01.jpg scan_box=40,2032,1534,2165 size=700x62
2026-12-03 19:27:34 UTC  CROP  P35 P35_c01.jpg scan_box=298,1788,1378,1860 size=700x47
2026-12-03 19:27:34 UTC  CROP  P37 P37_c01.jpg scan_box=6,590,258,966 size=469x700 on=G02
2026-12-03 19:28:45 UTC  READINGS  places=23 letters=43 seen_sha256=e6759366d2685add5a24fb8aa6f60de1a4b517bc99c8356ea7c4f6fd30f13c4c
2026-12-03 19:29:45 UTC  CROP  P19 P19_c02.jpg scan_box=273,862,772,959 size=700x136
2026-12-03 19:29:45 UTC  CROP  P32 P32_c02.jpg scan_box=204,1724,341,1776 size=700x266
2026-12-03 19:29:45 UTC  CROP  P38 P38_c01.jpg scan_box=349,1331,424,1412 size=648x700 on=G04
2026-12-03 19:31:27 UTC  CROP  X01 X01_c01.jpg scan_box=274,891,571,958 size=700x158 on=G03
2026-12-03 19:32:25 UTC  APPLY-STOPPED  rows P24 and P37 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:32:42 UTC  APPLY  places=23 changed=15 page_sha256=75e4a940b85d8a2459ab43dddcd1dc847ba2f8ceecc44e21e2cff1339da9923f answers_sha256=edfee10fdd508145150cb8b629adf43b4c2cf793d68bbba96bb4d939ad7d7814 unknown_commands=0
2026-12-03 19:32:42 UTC  DONE  all conditions hold
```
