# How the run worked: Q32_05_32_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_05_32_037

Page: cote 32, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 18:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:24:20 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-03 18:25:27 UTC  CROP  P01 P01_c01.jpg scan_box=614,145,895,377 size=700x578
2026-12-03 18:25:28 UTC  CROP  P02 P02_c01.jpg scan_box=855,385,918,453 size=649x700
2026-12-03 18:25:28 UTC  CROP  P04 P04_c01.jpg scan_box=1156,481,1307,540 size=700x274
2026-12-03 18:25:28 UTC  CROP  P08 P08_c01.jpg scan_box=607,786,1058,875 size=700x138
2026-12-03 18:25:28 UTC  CROP  P12 P12_c01.jpg scan_box=368,1144,625,1244 size=700x272
2026-12-03 18:25:28 UTC  CROP  P12 P12_c02.jpg scan_box=499,1299,644,1376 size=700x372
2026-12-03 18:25:28 UTC  CROP  P12 P12_c03.jpg scan_box=1135,1149,1269,1225 size=700x397
2026-12-03 18:25:29 UTC  CROP  P14 P14_c01.jpg scan_box=158,1453,283,1582 size=678x700
2026-12-03 18:25:29 UTC  CROP  P16 P16_c01.jpg scan_box=746,1745,843,1813 size=700x491
2026-12-03 18:25:29 UTC  CROP  P17 P17_c01.jpg scan_box=408,1789,702,1880 size=700x217
2026-12-03 18:25:29 UTC  CROP  P18 P18_c01.jpg scan_box=750,1799,967,1894 size=700x306
2026-12-03 18:25:29 UTC  CROP  P19 P19_c01.jpg scan_box=1368,1831,1508,1884 size=700x265
2026-12-03 18:25:29 UTC  CROP  P20 P20_c01.jpg scan_box=0,1435,336,1730 size=700x615
2026-12-03 18:25:30 UTC  CROP  P22 P22_c01.jpg scan_box=1351,1844,1668,2001 size=700x347
2026-12-03 18:25:30 UTC  CROP  P23 P23_c01.jpg scan_box=1087,1947,1588,2081 size=700x187
2026-12-03 18:26:14 UTC  CROP  P24 P24_c01.jpg scan_box=1087,2046,1664,2150 size=700x126
2026-12-03 18:26:14 UTC  CROP  P25 P25_c01.jpg scan_box=11,1878,355,2123 size=700x499
2026-12-03 18:27:23 UTC  READINGS  places=18 letters=36 seen_sha256=a28804fea306e5ffc793ac5570b4f98250bcbde786c0abf924560aeedfdbdad3
2026-12-03 18:28:30 UTC  CROP  P20 P20_c02.jpg scan_box=11,458,80,558 size=483x700
2026-12-03 18:28:30 UTC  CROP  P23 P23_c02.jpg scan_box=1412,1871,1657,1993 size=700x349
2026-12-03 18:28:30 UTC  CROP  P24 P24_c02.jpg scan_box=187,2023,821,2146 size=700x136
2026-12-03 18:28:30 UTC  CROP  P25 P25_c02.jpg scan_box=809,2023,1405,2146 size=700x144
2026-12-03 18:30:22 UTC  CROP  P25 P25_c03.jpg scan_box=740,1951,1130,2119 size=700x302
2026-12-03 18:34:09 UTC  APPLY  places=18 changed=5 page_sha256=1c50962d1d47caac0787f9a6e56c43902ca02c599f5dfbfcf189a16455d1d0b9 answers_sha256=4caa9d0d9ad65a914af6c37c9ab80486c1b2c09b1b4196d78af14f9e70b39635 unknown_commands=0
2026-12-03 18:34:09 UTC  DONE  all conditions hold
2026-12-03 18:34:29 UTC  DONE  all conditions hold
```
