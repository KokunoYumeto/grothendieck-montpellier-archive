# How the run worked: Q107_02_107_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_02_107_019

Page: cote 107, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:18 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=29
2026-12-02 12:19:30 UTC  CROP  P01 P01_c01.jpg scan_box=502,92,636,176 size=700x439
2026-12-02 12:19:31 UTC  CROP  P02 P02_c01.jpg scan_box=1261,80,1335,153 size=700x691
2026-12-02 12:19:31 UTC  CROP  P03 P03_c01.jpg scan_box=1017,179,1139,285 size=700x608
2026-12-02 12:19:31 UTC  CROP  P04 P04_c01.jpg scan_box=1143,281,1238,349 size=700x501
2026-12-02 12:19:31 UTC  CROP  P04 P04_c02.jpg scan_box=1358,303,1517,383 size=700x352
2026-12-02 12:19:32 UTC  CROP  P05 P05_c01.jpg scan_box=350,588,427,662 size=700x673
2026-12-02 12:19:32 UTC  CROP  P07 P07_c01.jpg scan_box=1219,1012,1295,1059 size=700x433
2026-12-02 12:19:32 UTC  CROP  P08 P08_c01.jpg scan_box=401,1117,637,1209 size=700x273
2026-12-02 12:19:32 UTC  CROP  P08 P08_c02.jpg scan_box=643,1112,861,1206 size=700x302
2026-12-02 12:19:33 UTC  CROP  P09 P09_c01.jpg scan_box=584,1439,926,1641 size=700x413
2026-12-02 12:19:33 UTC  CROP  P09 P09_c02.jpg scan_box=931,1422,1342,1632 size=700x358
2026-12-02 12:19:33 UTC  CROP  P13 P13_c01.jpg scan_box=1284,1876,1457,1966 size=700x364
2026-12-02 12:19:33 UTC  CROP  P15 P15_c01.jpg scan_box=593,2007,668,2087 size=656x700
2026-12-02 12:19:34 UTC  CROP  P20 P20_c01.jpg scan_box=1799,2091,1920,2154 size=700x364
2026-12-02 12:19:34 UTC  CROP  P21 P21_c01.jpg scan_box=861,2130,1460,2250 size=700x140
2026-12-02 12:19:34 UTC  CROP  P23 P23_c01.jpg scan_box=751,2244,1026,2356 size=700x285
2026-12-02 12:19:34 UTC  CROP  P25 P25_c01.jpg scan_box=251,2395,407,2477 size=700x368
2026-12-02 12:19:35 UTC  CROP  P26 P26_c01.jpg scan_box=717,2467,887,2540 size=700x301
2026-12-02 12:19:35 UTC  CROP  P27 P27_c01.jpg scan_box=1644,2462,2100,2551 size=700x137
2026-12-02 12:19:35 UTC  CROP  P29 P29_c01.jpg scan_box=769,2797,1050,2920 size=700x306
2026-12-02 12:21:21 UTC  READINGS  places=17 letters=33 seen_sha256=d4b2e7f35f1504550ce96c5d3226c0b8552c86936a3b5813c62616e9db39cc98
2026-12-02 12:24:24 UTC  CROP  X01 X01_c01.jpg scan_box=1903,1480,1966,1580 size=441x700 on=G04
2026-12-02 12:26:12 UTC  APPLY  places=17 changed=6 page_sha256=12d319c55fc16fb304959bbd9783391b967a8a814b6c82a22137d9be22e97c7f answers_sha256=926b3ea6144ac51fef5e35d9d80024a309b969c71f339961fdcce3eea5810e83 unknown_commands=0
2026-12-02 12:26:12 UTC  DONE  all conditions hold
2026-12-02 13:03:15 UTC  DONE  all conditions hold
```
