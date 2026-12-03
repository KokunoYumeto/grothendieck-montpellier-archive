# How the run worked: Q57_36_57_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_36_57_268

Page: cote 57, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 12:07:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: P26 (none (G04 x0.82)).

## The log

```
2026-12-03 11:59:43 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=36
2026-12-03 12:00:56 UTC  CROP  P02 P02_c01.jpg scan_box=1139,322,1397,470 size=700x402
2026-12-03 12:00:56 UTC  CROP  P03 P03_c01.jpg scan_box=1236,390,1592,471 size=700x159
2026-12-03 12:00:57 UTC  CROP  P04 P04_c01.jpg scan_box=278,508,576,615 size=700x251
2026-12-03 12:00:57 UTC  CROP  P06 P06_c01.jpg scan_box=1148,443,1659,549 size=700x145
2026-12-03 12:00:58 UTC  CROP  P07 P07_c01.jpg scan_box=636,625,1088,723 size=700x152
2026-12-03 12:00:58 UTC  CROP  P08 P08_c01.jpg scan_box=1316,600,1665,721 size=700x243
2026-12-03 12:00:58 UTC  CROP  P10 P10_c01.jpg scan_box=1131,852,1555,918 size=700x109
2026-12-03 12:00:59 UTC  CROP  P15 P15_c01.jpg scan_box=974,1146,1097,1236 size=700x512
2026-12-03 12:01:00 UTC  CROP  P16 P16_c01.jpg scan_box=1134,1141,1351,1226 size=700x274
2026-12-03 12:01:00 UTC  CROP  P18 P18_c01.jpg scan_box=1391,1154,1662,1241 size=700x225
2026-12-03 12:01:01 UTC  CROP  P20 P20_c01.jpg scan_box=305,1379,685,1469 size=700x166
2026-12-03 12:01:01 UTC  CROP  P22 P22_c01.jpg scan_box=327,1464,863,1552 size=700x115
2026-12-03 12:01:02 UTC  CROP  P24 P24_c01.jpg scan_box=676,1539,792,1630 size=700x549
2026-12-03 12:01:02 UTC  CROP  P25 P25_c01.jpg scan_box=1016,1534,1146,1640 size=700x571
2026-12-03 12:01:03 UTC  CROP  P28 P28_c01.jpg scan_box=1259,1591,1513,1724 size=700x367
2026-12-03 12:01:03 UTC  CROP  P29 P29_c01.jpg scan_box=328,1770,600,1856 size=700x221
2026-12-03 12:01:04 UTC  CROP  P30 P30_c01.jpg scan_box=1059,1741,1416,1837 size=700x188
2026-12-03 12:01:04 UTC  CROP  P31 P31_c01.jpg scan_box=196,1849,558,1933 size=700x162
2026-12-03 12:01:04 UTC  CROP  P33 P33_c01.jpg scan_box=1080,1838,1623,1925 size=700x112
2026-12-03 12:01:05 UTC  CROP  P34 P34_c01.jpg scan_box=832,1935,1220,2020 size=700x153
2026-12-03 12:01:05 UTC  CROP  P35 P35_c01.jpg scan_box=513,2035,603,2094 size=700x459
2026-12-03 12:01:06 UTC  CROP  P36 P36_c01.jpg scan_box=784,2020,896,2096 size=700x475
2026-12-03 12:01:06 UTC  CROP  P38 P38_c01.jpg scan_box=15,899,280,1435 size=346x700 on=G03
2026-12-03 12:03:37 UTC  CROP  P38 P38_c02.jpg scan_box=112,1125,271,1333 size=535x700 on=G03
2026-12-03 12:04:09 UTC  READINGS  places=27 letters=51 seen_sha256=dc8078edbc39fb587cdf79bf532b711cffa140dce84b23117056cff9fce51bb3
2026-12-03 12:05:29 UTC  CROP  P32 P32_c01.jpg scan_box=1082,1840,1195,1917 size=700x477
2026-12-03 12:05:29 UTC  CROP  P33 P33_c02.jpg scan_box=1380,1840,1621,1920 size=700x232
2026-12-03 12:05:30 UTC  CROP  P34 P34_c02.jpg scan_box=910,1957,991,2021 size=700x553
2026-12-03 12:07:12 UTC  APPLY  places=27 changed=13 page_sha256=0fe19009dfd9de3a20c8580c46433ce1006b0887fa6166c5b3eb9409dcae5fa5 answers_sha256=0829d1bbbc662c41c1c63706164aad15f3107c39c45a3f2eb4c9c615b4a5f12c unknown_commands=0
2026-12-03 12:07:12 UTC  DONE  all conditions hold
```
