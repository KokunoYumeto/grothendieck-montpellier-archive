# How the run worked: R161x2_01_161-2_039

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run R161x2_01_161-2_039

Page: cote 161-2, scan 39. Written by tools/done.py from out/progress.log, 2026-12-01 18:15:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:54:18 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=22
2026-12-01 17:55:57 UTC  CROP  P01 P01_c01.jpg scan_box=147,66,302,113 size=700x212
2026-12-01 17:55:58 UTC  CROP  P04 P04_c01.jpg scan_box=93,111,406,177 size=700x148
2026-12-01 17:55:58 UTC  CROP  P14 P14_c01.jpg scan_box=517,318,716,364 size=700x162
2026-12-01 17:55:58 UTC  CROP  P27 P27_c01.jpg scan_box=1144,486,1373,554 size=700x208
2026-12-01 17:55:58 UTC  CROP  P31 P31_c01.jpg scan_box=416,494,623,559 size=700x220
2026-12-01 17:55:58 UTC  CROP  P40 P40_c01.jpg scan_box=1070,650,1370,710 size=700x140
2026-12-01 17:55:59 UTC  CROP  P42 P42_c01.jpg scan_box=890,710,1064,777 size=700x270
2026-12-01 17:55:59 UTC  CROP  P42 P42_c02.jpg scan_box=1051,713,1237,778 size=700x245
2026-12-01 17:55:59 UTC  CROP  P45 P45_c01.jpg scan_box=892,769,1120,823 size=700x166
2026-12-01 17:55:59 UTC  CROP  P50 P50_c01.jpg scan_box=250,891,515,937 size=700x122
2026-12-01 17:55:59 UTC  CROP  P51 P51_c01.jpg scan_box=87,971,376,1056 size=700x206 on=page.jpg
2026-12-01 17:55:59 UTC  CROP  P52 P52_c01.jpg scan_box=409,1031,594,1129 size=700x371
2026-12-01 17:56:00 UTC  CROP  P53 P53_c01.jpg scan_box=776,1010,1007,1131 size=700x367
2026-12-01 17:56:02 UTC  CROP  P55 P55_c01.jpg scan_box=1144,1040,1365,1100 size=700x190
2026-12-01 17:56:02 UTC  CROP  P59 P59_c01.jpg scan_box=1197,1132,1370,1195 size=700x255
2026-12-01 17:56:03 UTC  CROP  P61 P61_c01.jpg scan_box=1223,1166,1380,1238 size=700x321
2026-12-01 17:56:03 UTC  CROP  P62 P62_c01.jpg scan_box=1002,1231,1269,1291 size=700x157
2026-12-01 17:56:03 UTC  CROP  P63 P63_c01.jpg scan_box=1137,1251,1376,1330 size=700x231
2026-12-01 17:56:03 UTC  CROP  P76 P76_c01.jpg scan_box=1170,1407,1367,1474 size=700x238
2026-12-01 17:56:04 UTC  CROP  P78 P78_c01.jpg scan_box=1010,1557,1365,1668 size=700x219
2026-12-01 17:56:04 UTC  CROP  P83 P83_c01.jpg scan_box=1090,1663,1347,1715 size=700x142
2026-12-01 17:56:04 UTC  CROP  P84 P84_c01.jpg scan_box=301,1683,693,1765 size=700x146 on=page.jpg
2026-12-01 17:56:56 UTC  CROP  P40 P40_c02.jpg scan_box=1146,684,1370,735 size=700x159
2026-12-01 17:57:30 UTC  READINGS  places=21 letters=42 seen_sha256=606c438d0ba5d4482143fb26ad2f351dfb031af36e8f7afaf322ab6459d99e29
2026-12-01 18:00:18 UTC  APPLY  places=21 changed=8 page_sha256=388d89cb7bbd978c22b053b6af40ccb24616ee9a924224fea9693aaa604c5f77 answers_sha256=0a217d1aca96808e0a72da878137400ad638b9573048bf07b46892d3e2ce59db unknown_commands=0
2026-12-01 18:00:18 UTC  DONE  all conditions hold
2026-12-01 18:15:01 UTC  DONE  all conditions hold
```
