# How the run worked: Q58_08_58_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_08_58_013

Page: cote 58, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:21:11 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-02 08:23:20 UTC  CROP  P01 P01_c01.jpg scan_box=1311,89,1460,187 size=700x460
2026-12-02 08:23:20 UTC  CROP  P02 P02_c01.jpg scan_box=502,166,860,257 size=700x178
2026-12-02 08:23:20 UTC  CROP  P03 P03_c01.jpg scan_box=1132,204,1340,274 size=700x236
2026-12-02 08:23:21 UTC  CROP  P04 P04_c01.jpg scan_box=362,296,518,381 size=700x381
2026-12-02 08:23:21 UTC  CROP  P05 P05_c01.jpg scan_box=754,385,950,488 size=700x368
2026-12-02 08:23:21 UTC  CROP  P07 P07_c01.jpg scan_box=631,628,1199,718 size=700x111
2026-12-02 08:23:21 UTC  CROP  P11 P11_c01.jpg scan_box=1448,829,1581,912 size=700x437
2026-12-02 08:23:21 UTC  CROP  P13 P13_c01.jpg scan_box=587,1064,909,1154 size=700x196
2026-12-02 08:23:22 UTC  CROP  P14 P14_c01.jpg scan_box=993,1046,1416,1167 size=700x200
2026-12-02 08:23:22 UTC  CROP  P17 P17_c01.jpg scan_box=732,1311,865,1380 size=700x363
2026-12-02 08:23:22 UTC  CROP  P19 P19_c01.jpg scan_box=1276,1532,1642,1663 size=700x251
2026-12-02 08:23:22 UTC  CROP  P21 P21_c01.jpg scan_box=1208,1726,1403,1825 size=700x355
2026-12-02 08:23:22 UTC  CROP  P22 P22_c01.jpg scan_box=449,1841,578,1945 size=700x564
2026-12-02 08:23:22 UTC  CROP  P23 P23_c01.jpg scan_box=650,1852,778,1921 size=700x377
2026-12-02 08:23:23 UTC  CROP  P25 P25_c01.jpg scan_box=1287,1849,1467,1917 size=700x264
2026-12-02 08:23:23 UTC  CROP  P26 P26_c01.jpg scan_box=1492,1950,1665,2035 size=700x344
2026-12-02 08:23:23 UTC  CROP  P26 P26_c02.jpg scan_box=980,1942,1132,2018 size=700x350
2026-12-02 08:23:23 UTC  CROP  P27 P27_c01.jpg scan_box=890,2018,1267,2076 size=700x108
2026-12-02 08:23:23 UTC  CROP  P28 P28_c01.jpg scan_box=1447,2009,1546,2088 size=700x559
2026-12-02 08:23:23 UTC  CROP  P29 P29_c01.jpg scan_box=1426,2009,1553,2084 size=700x413
2026-12-02 08:23:24 UTC  CROP  P32 P32_c01.jpg scan_box=140,1657,484,1825 size=700x342
2026-12-02 08:23:24 UTC  CROP  P33 P33_c01.jpg scan_box=63,1878,431,2084 size=700x392 on=G05
2026-12-02 08:24:33 UTC  READINGS  places=22 letters=42 seen_sha256=4e006f79b60b02c2f2c516671f91cd63fcbf4a69cffdbaf7652cf5dea0e56c45
2026-12-02 08:26:00 UTC  CROP  P05 P05_c02.jpg scan_box=495,1940,596,2014 size=700x513 on=G05
2026-12-02 08:27:01 UTC  CROP  P05 P05_c03.jpg scan_box=1093,293,1388,374 size=700x192
2026-12-02 08:29:02 UTC  APPLY  places=22 changed=12 page_sha256=dd5bd164dd06af48e54134d8c8a8f80a8d4cda64cd1e47acb01c19cd2cd7a66d answers_sha256=9796b356838ead52c21de5f3b58d3c36ba869684696da22ae51b841e9e9dd8d3 unknown_commands=0
2026-12-02 08:29:03 UTC  DONE  all conditions hold
2026-12-02 09:01:24 UTC  DONE  all conditions hold
```
