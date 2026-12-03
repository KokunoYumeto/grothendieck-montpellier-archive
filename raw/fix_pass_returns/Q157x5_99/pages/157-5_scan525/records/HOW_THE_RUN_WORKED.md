# How the run worked: Q157x5_99_157-5_525

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_99_157-5_525

Page: cote 157-5, scan 525. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:05 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=32
2026-12-03 15:32:56 UTC  CROP  P01 P01_c01.jpg scan_box=372,108,531,187 size=700x348
2026-12-03 15:32:56 UTC  CROP  P07 P07_c01.jpg scan_box=442,343,904,469 size=700x191
2026-12-03 15:32:56 UTC  CROP  P07 P07_c02.jpg scan_box=903,335,1272,458 size=700x233
2026-12-03 15:32:57 UTC  CROP  P07 P07_c03.jpg scan_box=1250,339,1667,458 size=700x200
2026-12-03 15:32:57 UTC  CROP  P11 P11_c01.jpg scan_box=410,538,810,642 size=700x182
2026-12-03 15:32:57 UTC  CROP  P11 P11_c02.jpg scan_box=799,537,1180,629 size=700x169
2026-12-03 15:32:57 UTC  CROP  P11 P11_c03.jpg scan_box=1198,537,1548,632 size=700x190
2026-12-03 15:32:58 UTC  CROP  P13 P13_c01.jpg scan_box=365,691,961,838 size=700x173
2026-12-03 15:32:58 UTC  CROP  P14 P14_c01.jpg scan_box=1090,741,1598,845 size=700x143
2026-12-03 15:32:58 UTC  CROP  P18 P18_c01.jpg scan_box=463,1135,563,1192 size=700x399
2026-12-03 15:32:59 UTC  CROP  P24 P24_c01.jpg scan_box=602,1513,1008,1624 size=700x191
2026-12-03 15:32:59 UTC  CROP  P26 P26_c01.jpg scan_box=1200,1521,1363,1634 size=700x485
2026-12-03 15:32:59 UTC  CROP  P27 P27_c01.jpg scan_box=281,1749,614,1862 size=700x238
2026-12-03 15:32:59 UTC  CROP  P29 P29_c01.jpg scan_box=627,1958,735,2032 size=700x480
2026-12-03 15:33:00 UTC  CROP  P30 P30_c01.jpg scan_box=929,1905,1108,2014 size=700x426
2026-12-03 15:33:00 UTC  CROP  P32 P32_c01.jpg scan_box=528,2012,1128,2111 size=700x116
2026-12-03 15:33:00 UTC  CROP  P32 P32_c02.jpg scan_box=552,2123,978,2232 size=700x179
2026-12-03 15:33:01 UTC  CROP  P32 P32_c03.jpg scan_box=1205,2106,1653,2202 size=700x150
2026-12-03 15:34:45 UTC  READINGS  places=12 letters=12 seen_sha256=30a06415b4410ea564608a8f1274de36628821831dfa267c1d5bdc68bbe8fc97
2026-12-03 15:36:50 UTC  CROP  X01 X01_c01.jpg scan_box=803,775,1020,854 size=700x255 on=G02
2026-12-03 15:39:03 UTC  APPLY  places=12 changed=11 page_sha256=2b9840bc822119efb032e69d6721854b551cac3dca1ad0bedab3c7ccfb9c2c18 answers_sha256=9cdf11b15fc3ed09bfff432fc199de18241a16d0070a5497b82f51787db79c4b unknown_commands=0
2026-12-03 15:39:03 UTC  DONE  all conditions hold
2026-12-03 16:04:13 UTC  DONE  all conditions hold
```
