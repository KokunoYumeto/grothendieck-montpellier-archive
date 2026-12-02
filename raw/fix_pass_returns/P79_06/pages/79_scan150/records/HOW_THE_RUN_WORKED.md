# How the run worked: P79_06_79_150

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_06_79_150

Page: cote 79, scan 150. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 1 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:15 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-01 18:43:19 UTC  CROP  P02 P02_c01.jpg scan_box=840,138,1026,214 size=700x286
2026-12-01 18:43:19 UTC  CROP  P03 P03_c01.jpg scan_box=857,223,1313,315 size=700x141
2026-12-01 18:43:20 UTC  CROP  P05 P05_c01.jpg scan_box=1319,338,1574,426 size=700x242
2026-12-01 18:43:20 UTC  CROP  P06 P06_c01.jpg scan_box=543,526,880,641 size=700x239
2026-12-01 18:43:20 UTC  CROP  P06 P06_c02.jpg scan_box=762,526,1113,636 size=700x219
2026-12-01 18:43:21 UTC  CROP  P06 P06_c03.jpg scan_box=794,633,1070,769 size=700x345
2026-12-01 18:43:21 UTC  CROP  P07 P07_c01.jpg scan_box=1060,757,1549,924 size=700x239
2026-12-01 18:43:22 UTC  CROP  P07 P07_c02.jpg scan_box=1002,905,1662,1048 size=700x152
2026-12-01 18:43:22 UTC  CROP  P08 P08_c01.jpg scan_box=705,1054,1469,1159 size=700x96
2026-12-01 18:43:23 UTC  CROP  P10 P10_c01.jpg scan_box=378,1286,556,1354 size=700x267
2026-12-01 18:43:23 UTC  CROP  P11 P11_c01.jpg scan_box=633,1249,741,1313 size=700x415
2026-12-01 18:43:23 UTC  CROP  P15 P15_c01.jpg scan_box=416,1505,485,1580 size=644x700
2026-12-01 18:43:23 UTC  CROP  P16 P16_c01.jpg scan_box=481,1488,677,1557 size=700x246
2026-12-01 18:43:24 UTC  CROP  P17 P17_c01.jpg scan_box=653,1474,782,1543 size=700x374
2026-12-01 18:43:24 UTC  CROP  P18 P18_c01.jpg scan_box=735,1404,1232,1532 size=700x180
2026-12-01 18:43:24 UTC  CROP  P18 P18_c02.jpg scan_box=1155,1400,1683,1485 size=700x113
2026-12-01 18:43:25 UTC  CROP  P19 P19_c01.jpg scan_box=1315,1463,1445,1518 size=700x296
2026-12-01 18:43:25 UTC  CROP  P23 P23_c01.jpg scan_box=538,1683,814,1836 size=700x388
2026-12-01 18:43:25 UTC  CROP  P23 P23_c02.jpg scan_box=832,1674,1250,1789 size=700x193
2026-12-01 18:43:26 UTC  CROP  P24 P24_c01.jpg scan_box=557,1871,1105,1978 size=700x137 on=G05
2026-12-01 18:43:27 UTC  CROP  P25 P25_c01.jpg scan_box=280,2027,354,2113 size=602x700 on=G05
2026-12-01 18:43:28 UTC  CROP  P26 P26_c01.jpg scan_box=778,1956,1008,2030 size=700x225
2026-12-01 18:43:29 UTC  CROP  P27 P27_c01.jpg scan_box=457,2029,836,2130 size=700x187 on=G05
2026-12-01 18:43:29 UTC  CROP  P28 P28_c01.jpg scan_box=1307,1998,1658,2100 size=700x203
2026-12-01 18:43:30 UTC  CROP  P29 P29_c01.jpg scan_box=276,2119,907,2218 size=700x110
2026-12-01 18:43:30 UTC  CROP  P31 P31_c01.jpg scan_box=1044,2205,1382,2301 size=700x199
2026-12-02 08:05:35 UTC  READINGS  places=22 letters=43 seen_sha256=0b16ef73a4f8517a49d1a72cceb89e95c5bc04021f53e447156973cdf04782d4
2026-12-02 08:08:49 UTC  APPLY  places=22 changed=9 page_sha256=b084c6d41d87e55c7cd3b05856dc5df8b87d4e70089a527dfffbc1d357be1141 answers_sha256=72720c1e4b2741f434e8781856f6936fc4580a64d6b4142948b60368f8158e83 unknown_commands=0
2026-12-02 08:08:49 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:09:44 UTC  CROP-REFUSED  P09 used=26 cap=26
2026-12-02 08:10:37 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-02 08:10:37 UTC  CROP  P09 P09_c01.jpg scan_box=1442,1139,1651,1240 size=700x338
2026-12-02 08:11:31 UTC  APPLY  places=22 changed=9 page_sha256=b084c6d41d87e55c7cd3b05856dc5df8b87d4e70089a527dfffbc1d357be1141 answers_sha256=6a063354d2e650118a791c84a2f8520376b3ec440ff4678174a61b8ca2db6a3c unknown_commands=0
2026-12-02 08:11:31 UTC  DONE  all conditions hold
2026-12-02 08:37:36 UTC  DONE  all conditions hold
```
