# How the run worked: Q31_03_31_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_03_31_068

Page: cote 31, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:13 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=32
2026-12-02 09:21:29 UTC  CROP  P03 P03_c01.jpg scan_box=1208,151,1292,235 size=700x700
2026-12-02 09:21:29 UTC  CROP  P04 P04_c01.jpg scan_box=623,235,735,315 size=700x500
2026-12-02 09:21:30 UTC  CROP  P05 P05_c01.jpg scan_box=731,255,805,315 size=700x568
2026-12-02 09:21:30 UTC  CROP  P06 P06_c01.jpg scan_box=966,208,1289,293 size=700x184
2026-12-02 09:21:30 UTC  CROP  P07 P07_c01.jpg scan_box=592,338,814,429 size=700x287
2026-12-02 09:21:30 UTC  CROP  P07 P07_c02.jpg scan_box=1005,330,1266,431 size=700x271
2026-12-02 09:21:30 UTC  CROP  P08 P08_c01.jpg scan_box=523,439,991,533 size=700x141
2026-12-02 09:21:30 UTC  CROP  P09 P09_c01.jpg scan_box=310,577,518,660 size=700x279
2026-12-02 09:21:30 UTC  CROP  P10 P10_c01.jpg scan_box=974,538,1116,661 size=700x606
2026-12-02 09:21:31 UTC  CROP  P14 P14_c01.jpg scan_box=450,675,539,756 size=700x637
2026-12-02 09:21:31 UTC  CROP  P15 P15_c01.jpg scan_box=1126,657,1418,755 size=700x235
2026-12-02 09:21:31 UTC  CROP  P16 P16_c01.jpg scan_box=61,878,283,1080 size=700x637
2026-12-02 09:21:31 UTC  CROP  P17 P17_c01.jpg scan_box=310,824,548,905 size=700x238
2026-12-02 09:21:31 UTC  CROP  P18 P18_c01.jpg scan_box=529,884,770,1001 size=700x340
2026-12-02 09:21:31 UTC  CROP  P18 P18_c02.jpg scan_box=834,871,1206,994 size=700x231
2026-12-02 09:21:32 UTC  CROP  P19 P19_c01.jpg scan_box=1287,884,1403,950 size=700x398
2026-12-02 09:21:32 UTC  CROP  P21 P21_c01.jpg scan_box=748,1087,1245,1179 size=700x130
2026-12-02 09:21:32 UTC  CROP  P22 P22_c01.jpg scan_box=1343,1073,1641,1166 size=700x218
2026-12-02 09:21:32 UTC  CROP  P24 P24_c01.jpg scan_box=663,1313,891,1393 size=700x246
2026-12-02 09:21:32 UTC  CROP  P25 P25_c01.jpg scan_box=1075,1303,1412,1394 size=700x189
2026-12-02 09:21:32 UTC  CROP  P25 P25_c02.jpg scan_box=1369,1283,1623,1394 size=700x306
2026-12-02 09:21:33 UTC  CROP  P26 P26_c01.jpg scan_box=51,1327,529,1409 size=700x120
2026-12-02 09:21:33 UTC  CROP  P27 P27_c01.jpg scan_box=67,1381,241,1454 size=700x294
2026-12-02 09:21:33 UTC  CROP  P29 P29_c01.jpg scan_box=357,1490,657,1559 size=700x161 on=G04
2026-12-02 09:21:33 UTC  CROP  P30 P30_c01.jpg scan_box=949,1489,1094,1556 size=700x323 on=G04
2026-12-02 09:21:33 UTC  CROP  P31 P31_c01.jpg scan_box=694,1582,814,1673 size=700x531
2026-12-02 09:21:33 UTC  CROP  P31 P31_c02.jpg scan_box=1081,1576,1328,1667 size=700x258
2026-12-02 09:21:34 UTC  CROP  P32 P32_c01.jpg scan_box=406,1882,612,1958 size=700x258
2026-12-02 09:21:34 UTC  CROP  P33 P33_c01.jpg scan_box=939,1765,1153,1866 size=700x330
2026-12-02 09:21:34 UTC  CROP  P33 P33_c02.jpg scan_box=1219,1769,1438,1853 size=700x268
2026-12-02 09:24:09 UTC  READINGS  places=27 letters=54 seen_sha256=3028efa6db635c20305b1303bea56c509b701b0d7c9a07ee4a4b601eea709feb
2026-12-02 09:26:33 UTC  CROP  P10 P10_c02.jpg scan_box=753,588,890,660 size=700x368
2026-12-02 09:28:30 UTC  APPLY  places=27 changed=7 page_sha256=60e7fcc6fe6dd32be1fe0036c65f6ab85fa9c46552e3a8a5c2d1bd1262f0e457 answers_sha256=30489a1db7b7e48608413843c69675752c3bd1cede7516ac694a33313b097cd0 unknown_commands=0
2026-12-02 09:28:30 UTC  DONE  all conditions hold
2026-12-02 09:49:14 UTC  DONE  all conditions hold
```
