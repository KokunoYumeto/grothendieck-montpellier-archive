# How the run worked: Q67_01_67_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_01_67_003

Page: cote 67, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:33 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=30
2026-12-02 09:24:09 UTC  CROP  P01 P01_c01.jpg scan_box=527,143,669,195 size=700x256
2026-12-02 09:24:09 UTC  CROP  P02 P02_c01.jpg scan_box=1285,169,1484,227 size=700x204
2026-12-02 09:24:09 UTC  CROP  P03 P03_c01.jpg scan_box=1511,159,1594,213 size=700x455
2026-12-02 09:24:10 UTC  CROP  P04 P04_c01.jpg scan_box=1212,309,1451,395 size=700x252
2026-12-02 09:24:10 UTC  CROP  P05 P05_c01.jpg scan_box=1507,332,1607,371 size=700x273
2026-12-02 09:24:10 UTC  CROP  P06 P06_c01.jpg scan_box=769,344,962,413 size=700x250
2026-12-02 09:24:10 UTC  CROP  P07 P07_c01.jpg scan_box=487,559,734,608 size=700x139
2026-12-02 09:24:10 UTC  CROP  P08 P08_c01.jpg scan_box=580,695,1123,769 size=700x95
2026-12-02 09:24:10 UTC  CROP  P09 P09_c01.jpg scan_box=991,752,1244,811 size=700x163
2026-12-02 09:24:11 UTC  CROP  P10 P10_c01.jpg scan_box=302,972,622,1072 size=700x219
2026-12-02 09:24:11 UTC  CROP  P11 P11_c01.jpg scan_box=702,961,994,1105 size=700x345
2026-12-02 09:24:11 UTC  CROP  P11 P11_c02.jpg scan_box=888,1012,1345,1084 size=700x110
2026-12-02 09:24:11 UTC  CROP  P16 P16_c01.jpg scan_box=948,1286,1167,1348 size=700x198
2026-12-02 09:24:11 UTC  CROP  P17 P17_c01.jpg scan_box=1034,1370,1326,1424 size=700x129
2026-12-02 09:24:11 UTC  CROP  P18 P18_c01.jpg scan_box=934,1472,1120,1554 size=700x309
2026-12-02 09:24:11 UTC  CROP  P19 P19_c01.jpg scan_box=1118,1485,1346,1537 size=700x160
2026-12-02 09:24:12 UTC  CROP  P20 P20_c01.jpg scan_box=923,1619,1273,1709 size=700x180
2026-12-02 09:24:12 UTC  CROP  P21 P21_c01.jpg scan_box=412,1333,486,1398 size=700x615
2026-12-02 09:24:12 UTC  CROP  P22 P22_c01.jpg scan_box=346,1437,396,1498 size=574x700
2026-12-02 09:24:12 UTC  CROP  P23 P23_c01.jpg scan_box=535,1611,608,1669 size=700x556
2026-12-02 09:24:24 UTC  CROP  P24 P24_c01.jpg scan_box=140,1704,375,1774 size=700x209
2026-12-02 09:24:25 UTC  CROP  P26 P26_c01.jpg scan_box=1351,1728,1604,1868 size=700x387
2026-12-02 09:24:25 UTC  CROP  P28 P28_c01.jpg scan_box=1337,2049,1633,2144 size=700x225
2026-12-02 09:24:25 UTC  CROP  P29 P29_c01.jpg scan_box=1375,2113,1622,2190 size=700x218
2026-12-02 09:24:25 UTC  CROP  P32 P32_c01.jpg scan_box=719,2266,882,2340 size=700x318
2026-12-02 09:24:26 UTC  CROP  P34 P34_c01.jpg scan_box=1105,2263,1345,2334 size=700x207
2026-12-02 09:26:04 UTC  READINGS  places=26 letters=48 seen_sha256=5036a573353bf6729d1e5e36af46b7f058dc85ed20683071591a55ae7b501a6b
2026-12-02 09:27:35 UTC  CROP  P26 P26_c02.jpg scan_box=931,1901,1120,1970 size=700x256
2026-12-02 09:29:29 UTC  APPLY  places=26 changed=12 page_sha256=9bcfa79944824b9291d90e63fdd48337baa995753f603d09733e10324ae7b987 answers_sha256=9a86c8dd0945f7b4b5f36b373a3907d985b4a7324207154d13b9256fdc0b4f6c unknown_commands=0
2026-12-02 09:29:29 UTC  DONE  all conditions hold
2026-12-02 10:07:15 UTC  DONE  all conditions hold
```
