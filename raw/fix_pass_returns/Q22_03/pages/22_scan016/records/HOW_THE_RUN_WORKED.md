# How the run worked: Q22_03_22_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_03_22_016

Page: cote 22, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:45 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=42
2026-12-02 08:33:34 UTC  CROP  P01 P01_c01.jpg scan_box=186,143,637,247 size=700x161
2026-12-02 08:33:35 UTC  CROP  P02 P02_c01.jpg scan_box=406,329,470,396 size=669x700
2026-12-02 08:33:35 UTC  CROP  P03 P03_c01.jpg scan_box=1036,330,1275,405 size=700x220
2026-12-02 08:33:35 UTC  CROP  P05 P05_c01.jpg scan_box=1074,408,1316,471 size=700x182
2026-12-02 08:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=1213,627,1363,691 size=700x299
2026-12-02 08:33:35 UTC  CROP  P10 P10_c01.jpg scan_box=417,824,484,892 size=690x700
2026-12-02 08:33:36 UTC  CROP  P11 P11_c01.jpg scan_box=953,831,1162,899 size=700x228
2026-12-02 08:33:36 UTC  CROP  P12 P12_c01.jpg scan_box=984,996,1071,1056 size=700x483
2026-12-02 08:33:36 UTC  CROP  P14 P14_c01.jpg scan_box=886,1059,962,1116 size=700x525
2026-12-02 08:33:36 UTC  CROP  P15 P15_c01.jpg scan_box=839,1136,916,1193 size=700x518
2026-12-02 08:33:36 UTC  CROP  P17 P17_c01.jpg scan_box=1078,1134,1149,1193 size=700x582
2026-12-02 08:33:37 UTC  CROP  P21 P21_c01.jpg scan_box=192,1347,724,1423 size=700x100
2026-12-02 08:33:37 UTC  CROP  P22 P22_c01.jpg scan_box=910,1328,1202,1391 size=700x151
2026-12-02 08:33:37 UTC  CROP  P22 P22_c02.jpg scan_box=1200,1327,1634,1395 size=700x110
2026-12-02 08:33:37 UTC  CROP  P23 P23_c01.jpg scan_box=821,1513,1174,1584 size=700x141
2026-12-02 08:33:37 UTC  CROP  P25 P25_c01.jpg scan_box=1551,1534,1675,1590 size=700x316
2026-12-02 08:33:37 UTC  CROP  P27 P27_c01.jpg scan_box=611,1595,736,1654 size=700x330
2026-12-02 08:33:38 UTC  CROP  P28 P28_c01.jpg scan_box=548,1666,654,1718 size=700x343
2026-12-02 08:33:38 UTC  CROP  P31 P31_c01.jpg scan_box=203,1727,490,1797 size=700x171
2026-12-02 08:33:38 UTC  CROP  P38 P38_c01.jpg scan_box=196,1940,246,2009 size=507x700
2026-12-02 08:33:38 UTC  CROP  P39 P39_c01.jpg scan_box=866,1941,931,2011 size=650x700
2026-12-02 08:33:38 UTC  CROP  P43 P43_c01.jpg scan_box=956,2078,1275,2157 size=700x173 on=G06
2026-12-02 08:33:38 UTC  CROP  P43 P43_c02.jpg scan_box=1255,2066,1663,2156 size=700x154 on=G06
2026-12-02 08:35:16 UTC  READINGS  places=21 letters=42 seen_sha256=bf21005131ac25a9279b1a9cf46979415b59c8af56a02871cc561be8538a62a2
2026-12-02 08:36:57 UTC  CROP  X01 X01_c01.jpg scan_box=720,1855,834,1973 size=676x700 on=G06
2026-12-02 08:38:24 UTC  APPLY  places=21 changed=14 page_sha256=a90eee1625ddd929005c382ee67ba2ca8a2eaf9159bce0dbbfeff92bb78fad88 answers_sha256=e4d57bbf957c8314c77f94909fb08d392034829c65848c6d81f15714abfec467 unknown_commands=0
2026-12-02 08:38:24 UTC  DONE  all conditions hold
2026-12-02 09:21:38 UTC  DONE  all conditions hold
```
