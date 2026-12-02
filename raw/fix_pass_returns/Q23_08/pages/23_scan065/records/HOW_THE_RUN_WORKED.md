# How the run worked: Q23_08_23_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_08_23_065

Page: cote 23, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 11 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:23 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=26
2026-12-02 11:44:32 UTC  CROP  P04 P04_c01.jpg scan_box=797,209,1042,277 size=700x194
2026-12-02 11:44:32 UTC  CROP  P04 P04_c02.jpg scan_box=1030,263,1299,335 size=700x187
2026-12-02 11:44:32 UTC  CROP  P04 P04_c03.jpg scan_box=1307,328,1587,398 size=700x175
2026-12-02 11:44:33 UTC  CROP  P05 P05_c01.jpg scan_box=659,519,846,599 size=700x299
2026-12-02 11:44:33 UTC  CROP  P06 P06_c01.jpg scan_box=1332,518,1542,588 size=700x233
2026-12-02 11:44:33 UTC  CROP  P07 P07_c01.jpg scan_box=56,687,123,752 size=700x679
2026-12-02 11:44:33 UTC  CROP  P08 P08_c01.jpg scan_box=711,672,834,727 size=700x313
2026-12-02 11:44:33 UTC  CROP  P09 P09_c01.jpg scan_box=657,920,767,987 size=700x426
2026-12-02 11:44:33 UTC  CROP  P11 P11_c01.jpg scan_box=57,1014,123,1097 size=557x700
2026-12-02 11:44:34 UTC  CROP  P13 P13_c01.jpg scan_box=587,1076,769,1156 size=700x308
2026-12-02 11:44:34 UTC  CROP  P14 P14_c01.jpg scan_box=54,1178,129,1251 size=700x681
2026-12-02 11:44:34 UTC  CROP  P15 P15_c01.jpg scan_box=419,1235,485,1292 size=700x605
2026-12-02 11:44:34 UTC  CROP  P16 P16_c01.jpg scan_box=55,1299,130,1366 size=700x625
2026-12-02 11:44:35 UTC  CROP  P20 P20_c01.jpg scan_box=1088,1407,1227,1487 size=700x403
2026-12-02 11:44:35 UTC  CROP  P21 P21_c01.jpg scan_box=52,1521,117,1583 size=700x668
2026-12-02 11:44:35 UTC  CROP  P22 P22_c01.jpg scan_box=47,1639,117,1703 size=700x640
2026-12-02 11:44:35 UTC  CROP  P25 P25_c01.jpg scan_box=1279,1859,1539,1930 size=700x191
2026-12-02 11:44:35 UTC  CROP  P27 P27_c01.jpg scan_box=52,676,241,753 size=700x285 on=G02
2026-12-02 11:44:35 UTC  CROP  P28 P28_c01.jpg scan_box=50,1014,243,1095 size=700x294 on=G03
2026-12-02 11:44:36 UTC  CROP  P29 P29_c01.jpg scan_box=50,1172,242,1251 size=700x288 on=G03
2026-12-02 11:44:36 UTC  CROP  P30 P30_c01.jpg scan_box=49,1305,246,1373 size=700x242 on=G04
2026-12-02 11:44:36 UTC  CROP  P31 P31_c01.jpg scan_box=47,1519,306,1591 size=700x195 on=G04
2026-12-02 11:44:36 UTC  CROP  P32 P32_c01.jpg scan_box=50,1642,215,1704 size=700x263 on=G04
2026-12-02 11:44:36 UTC  CROP  P34 P34_c01.jpg scan_box=36,1353,382,1546 size=700x390 on=G04
2026-12-02 11:45:36 UTC  READINGS  places=22 letters=42 seen_sha256=e2a6647bb140a75de29c318e0a2dd1004441bb1542b1ad5da88b8219ef40e3f2
2026-12-02 11:46:06 UTC  CROP  P09 P09_c02.jpg scan_box=910,920,1024,987 size=700x411
2026-12-02 11:46:06 UTC  CROP  P34 P34_c02.jpg scan_box=184,1394,270,1473 size=700x643 on=G04
2026-12-02 11:46:07 UTC  CROP  P34 P34_c03.jpg scan_box=159,1371,393,1536 size=700x494 on=G04
2026-12-02 11:51:18 UTC  APPLY  places=22 changed=3 page_sha256=ddca7bb652bc0811d720a721159309f4ad5de9337d3b3517347ec2b9bfd151bd answers_sha256=21c1e8e2840a8044370d37bc7c83dae942377ff9ad0afdfa0caf70db5e548ca0 unknown_commands=0
2026-12-02 11:51:19 UTC  DONE  all conditions hold
2026-12-02 11:52:34 UTC  DONE  all conditions hold
```
