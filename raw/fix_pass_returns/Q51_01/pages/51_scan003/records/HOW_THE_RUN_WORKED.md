# How the run worked: Q51_01_51_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_01_51_003

Page: cote 51, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 11:56:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 6 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-02 11:22:27 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=40
2026-12-02 11:24:05 UTC  CROP  P03 P03_c01.jpg scan_box=346,110,639,207 size=700x232
2026-12-02 11:24:05 UTC  CROP  P04 P04_c01.jpg scan_box=647,145,888,215 size=700x203
2026-12-02 11:24:06 UTC  CROP  P05 P05_c01.jpg scan_box=714,164,1095,257 size=700x171
2026-12-02 11:24:06 UTC  CROP  P05 P05_c02.jpg scan_box=1097,201,1314,257 size=700x181
2026-12-02 11:24:06 UTC  CROP  P06 P06_c01.jpg scan_box=261,464,418,542 size=700x348
2026-12-02 11:24:06 UTC  CROP  P07 P07_c01.jpg scan_box=1455,457,1637,532 size=700x288
2026-12-02 11:24:06 UTC  CROP  P08 P08_c01.jpg scan_box=538,539,743,630 size=700x311
2026-12-02 11:24:06 UTC  CROP  P12 P12_c01.jpg scan_box=319,706,881,817 size=700x138
2026-12-02 11:24:07 UTC  CROP  P13 P13_c01.jpg scan_box=1489,713,1604,784 size=700x432
2026-12-02 11:24:07 UTC  CROP  P15 P15_c01.jpg scan_box=963,822,1120,880 size=700x259
2026-12-02 11:24:07 UTC  CROP  P17 P17_c01.jpg scan_box=1139,874,1370,948 size=700x224
2026-12-02 11:24:07 UTC  CROP  P18 P18_c01.jpg scan_box=724,988,885,1068 size=700x348
2026-12-02 11:24:07 UTC  CROP  P19 P19_c01.jpg scan_box=821,985,946,1083 size=700x549
2026-12-02 11:24:08 UTC  CROP  P20 P20_c01.jpg scan_box=1154,1015,1312,1089 size=700x328
2026-12-02 11:24:08 UTC  CROP  P25 P25_c01.jpg scan_box=563,1276,1196,1358 size=700x91
2026-12-02 11:24:08 UTC  CROP  P26 P26_c01.jpg scan_box=652,1371,866,1455 size=700x275
2026-12-02 11:24:08 UTC  CROP  P27 P27_c01.jpg scan_box=1040,1369,1147,1445 size=700x497
2026-12-02 11:24:08 UTC  CROP  P28 P28_c01.jpg scan_box=1398,1374,1632,1453 size=700x236
2026-12-02 11:24:08 UTC  CROP  P30 P30_c01.jpg scan_box=1106,1477,1291,1552 size=700x284
2026-12-02 11:24:09 UTC  CROP  P32 P32_c01.jpg scan_box=389,1660,604,1746 size=700x280
2026-12-02 11:24:09 UTC  CROP  P33 P33_c01.jpg scan_box=1037,1656,1128,1743 size=700x669
2026-12-02 11:24:09 UTC  CROP  P34 P34_c01.jpg scan_box=1171,1664,1437,1739 size=700x197
2026-12-02 11:24:09 UTC  CROP  P38 P38_c01.jpg scan_box=1129,1977,1347,2054 size=700x247
2026-12-02 11:24:09 UTC  CROP  P39 P39_c01.jpg scan_box=1363,1985,1475,2055 size=700x438
2026-12-02 11:24:10 UTC  CROP  P40 P40_c01.jpg scan_box=1056,2085,1395,2142 size=700x118
2026-12-02 11:25:57 UTC  READINGS  places=26 letters=51 seen_sha256=7ef1312c37a5c662c6f6a2c0734b2337199a26785606ae03e130d6e2b270dc6a
2026-12-02 11:27:34 UTC  CROP  P05 P05_c03.jpg scan_box=912,318,1545,415 size=700x107
2026-12-02 11:29:28 UTC  APPLY  places=26 changed=10 page_sha256=6ca6896a32b3f9d27b954d48c1d52e0cc63963cff70fb24de163b4d45218ffe5 answers_sha256=73e9d9553ffbda945893813f762a699643b8c575cf4b844e5dbbf9462a774bae unknown_commands=0
2026-12-02 11:29:28 UTC  DONE  all conditions hold
2026-12-02 11:56:21 UTC  DONE  all conditions hold
```
