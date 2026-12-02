# How the run worked: Q93_10_93_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_10_93_196

Page: cote 93, scan 196. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:41 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=23
2026-12-02 08:47:35 UTC  CROP  P02 P02_c01.jpg scan_box=297,259,566,321 size=700x161
2026-12-02 08:47:35 UTC  CROP  P03 P03_c01.jpg scan_box=307,333,1052,406 size=700x69
2026-12-02 08:47:36 UTC  CROP  P04 P04_c01.jpg scan_box=392,426,545,486 size=700x275
2026-12-02 08:47:36 UTC  CROP  P05 P05_c01.jpg scan_box=1353,375,1463,453 size=700x496
2026-12-02 08:47:36 UTC  CROP  P06 P06_c01.jpg scan_box=304,604,454,668 size=700x299
2026-12-02 08:47:36 UTC  CROP  P07 P07_c01.jpg scan_box=488,584,576,672 size=700x700
2026-12-02 08:47:36 UTC  CROP  P08 P08_c01.jpg scan_box=656,598,749,661 size=700x474
2026-12-02 08:47:36 UTC  CROP  P09 P09_c01.jpg scan_box=826,594,958,656 size=700x329
2026-12-02 08:47:37 UTC  CROP  P10 P10_c01.jpg scan_box=1334,575,1427,639 size=700x482
2026-12-02 08:47:37 UTC  CROP  P11 P11_c01.jpg scan_box=343,874,686,953 size=700x161
2026-12-02 08:47:37 UTC  CROP  P12 P12_c01.jpg scan_box=1279,823,1410,883 size=700x321
2026-12-02 08:47:37 UTC  CROP  P13 P13_c01.jpg scan_box=317,945,520,1066 size=700x417
2026-12-02 08:47:37 UTC  CROP  P16 P16_c01.jpg scan_box=1037,1134,1112,1188 size=700x504
2026-12-02 08:47:37 UTC  CROP  P17 P17_c01.jpg scan_box=366,1390,435,1471 size=596x700
2026-12-02 08:47:38 UTC  CROP  P18 P18_c01.jpg scan_box=711,1388,834,1446 size=700x330
2026-12-02 08:47:38 UTC  CROP  P19 P19_c01.jpg scan_box=1010,1364,1287,1433 size=700x174
2026-12-02 08:47:38 UTC  CROP  P20 P20_c01.jpg scan_box=1321,1387,1611,1471 size=700x203 on=page.jpg
2026-12-02 08:47:38 UTC  CROP  P21 P21_c01.jpg scan_box=606,1464,851,1527 size=700x180
2026-12-02 08:47:38 UTC  CROP  P22 P22_c01.jpg scan_box=1065,1570,1550,1681 size=700x160
2026-12-02 08:47:39 UTC  CROP  P23 P23_c01.jpg scan_box=977,1977,1154,2062 size=700x336
2026-12-02 08:47:39 UTC  CROP  P24 P24_c01.jpg scan_box=22,1096,319,1450 size=587x700
2026-12-02 08:47:39 UTC  CROP  P24 P24_c02.jpg scan_box=22,1390,332,1771 size=570x700
2026-12-02 08:50:30 UTC  READINGS  places=20 letters=40 seen_sha256=b724719f244db02d8903fe8ef57136c6d9ba392790242c7d1183499ebc90a4a2
2026-12-02 08:53:47 UTC  CROP  X01 X01_c01.jpg scan_box=543,882,697,957 size=700x341 on=G02
2026-12-02 08:55:32 UTC  APPLY  places=20 changed=8 page_sha256=4328d28a8d028202a092dc570aed54b737aae088ee7297082a14368ac8d5a68b answers_sha256=a3f01d2e745a7cec831eeeafc284d9b092026364f4db1bba0d43bb4a97735a94 unknown_commands=0
2026-12-02 08:55:32 UTC  DONE  all conditions hold
2026-12-02 09:05:33 UTC  DONE  all conditions hold
```
