# How the run worked: Q19_11_19_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_11_19_060

Page: cote 19, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:32:06 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=37
2026-12-02 08:34:02 UTC  CROP  P01 P01_c01.jpg scan_box=887,111,975,172 size=700x485
2026-12-02 08:34:02 UTC  CROP  P02 P02_c01.jpg scan_box=484,194,1097,286 size=700x105
2026-12-02 08:34:02 UTC  CROP  P04 P04_c01.jpg scan_box=437,545,511,615 size=700x662
2026-12-02 08:34:02 UTC  CROP  P06 P06_c01.jpg scan_box=1063,537,1127,591 size=700x591
2026-12-02 08:34:03 UTC  CROP  P08 P08_c01.jpg scan_box=1375,474,1563,597 size=700x458
2026-12-02 08:34:03 UTC  CROP  P09 P09_c01.jpg scan_box=443,653,509,722 size=670x700
2026-12-02 08:34:03 UTC  CROP  P11 P11_c01.jpg scan_box=352,741,429,810 size=700x627
2026-12-02 08:34:03 UTC  CROP  P12 P12_c01.jpg scan_box=619,758,787,837 size=700x329
2026-12-02 08:34:03 UTC  CROP  P13 P13_c01.jpg scan_box=623,936,756,1071 size=690x700
2026-12-02 08:34:03 UTC  CROP  P13 P13_c02.jpg scan_box=985,932,1106,1068 size=623x700
2026-12-02 08:34:04 UTC  CROP  P14 P14_c01.jpg scan_box=465,1058,534,1126 size=700x690
2026-12-02 08:34:04 UTC  CROP  P16 P16_c01.jpg scan_box=463,1117,711,1192 size=700x212
2026-12-02 08:34:04 UTC  CROP  P17 P17_c01.jpg scan_box=1125,1245,1343,1340 size=700x305
2026-12-02 08:34:04 UTC  CROP  P17 P17_c02.jpg scan_box=563,1290,865,1350 size=700x139
2026-12-02 08:34:04 UTC  CROP  P17 P17_c03.jpg scan_box=1373,1252,1676,1348 size=700x222
2026-12-02 08:34:04 UTC  CROP  P18 P18_c01.jpg scan_box=532,1329,747,1394 size=700x212
2026-12-02 08:34:05 UTC  CROP  P19 P19_c01.jpg scan_box=974,1351,1279,1413 size=700x142
2026-12-02 08:34:05 UTC  CROP  P21 P21_c01.jpg scan_box=374,1453,537,1526 size=700x313
2026-12-02 08:34:05 UTC  CROP  P22 P22_c01.jpg scan_box=805,1434,974,1564 size=700x538
2026-12-02 08:34:05 UTC  CROP  P22 P22_c02.jpg scan_box=896,1593,1125,1660 size=700x205
2026-12-02 08:34:05 UTC  CROP  P23 P23_c01.jpg scan_box=355,1665,452,1730 size=700x469
2026-12-02 08:34:05 UTC  CROP  P32 P32_c01.jpg scan_box=888,1923,1197,1984 size=700x138
2026-12-02 08:34:06 UTC  CROP  P33 P33_c01.jpg scan_box=503,1989,626,2046 size=700x324
2026-12-02 08:34:06 UTC  CROP  P34 P34_c01.jpg scan_box=968,1979,1145,2032 size=700x210
2026-12-02 08:34:06 UTC  CROP  P35 P35_c01.jpg scan_box=1437,1979,1511,2031 size=700x492
2026-12-02 08:34:06 UTC  CROP  P37 P37_c01.jpg scan_box=975,2025,1267,2099 size=700x177
2026-12-02 08:34:06 UTC  CROP  P38 P38_c01.jpg scan_box=15,2034,121,2122 size=700x581 on=page.jpg
2026-12-02 08:34:43 UTC  CROP  P38 P38_c02.jpg scan_box=139,1968,338,2070 size=700x359 on=G05
2026-12-02 08:35:57 UTC  READINGS  places=24 letters=47 seen_sha256=c8d8574a975cf9336a25350ce37b7976f817a4b892903332b2fa16b2c9534e51
2026-12-02 08:39:10 UTC  APPLY  places=24 changed=7 page_sha256=f01cb4f616640dbd14ae581e2b672c6f304b4059911a1b2e59c3d5149a1a3df5 answers_sha256=b9acfb296553d5ddf658c63d569b784157c2ee69c24b61171656d2776ea03c7f unknown_commands=0
2026-12-02 08:39:10 UTC  DONE  all conditions hold
2026-12-02 09:06:01 UTC  DONE  all conditions hold
2026-12-02 09:07:01 UTC  DONE  all conditions hold
```
