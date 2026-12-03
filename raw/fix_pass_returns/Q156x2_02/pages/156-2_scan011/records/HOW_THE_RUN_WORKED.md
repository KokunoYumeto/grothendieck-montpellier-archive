# How the run worked: Q156x2_02_156-2_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_02_156-2_011

Page: cote 156-2, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 15:05:43 UTC.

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
| a letter | 8 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:47:02 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=16
2026-12-03 14:49:30 UTC  CROP  P01 P01_c01.jpg scan_box=523,95,777,188 size=700x256
2026-12-03 14:49:31 UTC  CROP  P03 P03_c01.jpg scan_box=1350,217,1659,317 size=700x227
2026-12-03 14:49:31 UTC  CROP  P04 P04_c01.jpg scan_box=1211,311,1516,436 size=700x287
2026-12-03 14:49:32 UTC  CROP  P05 P05_c01.jpg scan_box=983,653,1091,704 size=700x331
2026-12-03 14:49:32 UTC  CROP  P06 P06_c01.jpg scan_box=183,785,747,897 size=700x139 on=page.jpg
2026-12-03 14:49:33 UTC  CROP  P07 P07_c01.jpg scan_box=179,845,467,941 size=700x233 on=page.jpg
2026-12-03 14:49:33 UTC  CROP  P08 P08_c01.jpg scan_box=1261,934,1517,1037 size=700x282
2026-12-03 14:49:34 UTC  CROP  P10 P10_c01.jpg scan_box=1317,1044,1462,1133 size=700x430
2026-12-03 14:49:34 UTC  CROP  P11 P11_c01.jpg scan_box=611,1210,1138,1354 size=700x191
2026-12-03 14:49:35 UTC  CROP  P12 P12_c01.jpg scan_box=597,1314,1262,1433 size=700x125
2026-12-03 14:49:35 UTC  CROP  P13 P13_c01.jpg scan_box=827,1743,1202,1871 size=700x239
2026-12-03 14:49:35 UTC  CROP  P14 P14_c01.jpg scan_box=439,2007,818,2120 size=700x209
2026-12-03 14:49:36 UTC  CROP  P16 P16_c01.jpg scan_box=1323,2055,1643,2158 size=700x225
2026-12-03 14:49:36 UTC  CROP  P17 P17_c01.jpg scan_box=19,1084,331,1419 size=652x700 on=page.jpg
2026-12-03 14:49:37 UTC  CROP  P18 P18_c01.jpg scan_box=19,1343,475,1682 size=700x520 on=page.jpg
2026-12-03 14:49:37 UTC  CROP  P19 P19_c01.jpg scan_box=51,1658,315,1886 size=700x605 on=page.jpg
2026-12-03 14:49:38 UTC  CROP  P20 P20_c01.jpg scan_box=11,1905,303,2316 size=497x700 on=page.jpg
2026-12-03 14:51:03 UTC  CROP  P06 P06_c02.jpg scan_box=191,793,599,925 size=700x226 on=page.jpg
2026-12-03 14:51:03 UTC  CROP  P07 P07_c02.jpg scan_box=179,845,563,1001 size=700x284 on=page.jpg
2026-12-03 14:51:04 UTC  CROP  P17 P17_c02.jpg scan_box=15,697,467,1156 size=689x700 on=page.jpg
2026-12-03 14:51:04 UTC  CROP  P18 P18_c02.jpg scan_box=211,1088,655,1551 size=671x700 on=page.jpg
2026-12-03 14:51:05 UTC  CROP  P21 P21_c01.jpg scan_box=79,1849,331,2117 size=658x700 on=page.jpg
2026-12-03 14:52:08 UTC  READINGS  places=20 letters=39 seen_sha256=caac3df159d7f7b7a9a40d5121e4668153ce7e9a13afc05fb848500ee42c0e55
2026-12-03 14:54:00 UTC  CROP  P17 P17_c03.jpg scan_box=187,1263,295,1379 size=652x700 on=page.jpg
2026-12-03 14:57:58 UTC  APPLY  places=20 changed=11 page_sha256=be871087444c92ba0e335d0cb7fa74339ddb6f39ebc79a567523692ec9c01a9b answers_sha256=698fc568e878f693feddfcec8161f875f3c026830d7a44d5a2ddf66aa811d9a7 unknown_commands=0
2026-12-03 14:57:58 UTC  DONE  all conditions hold
2026-12-03 15:03:40 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:03:48 UTC  APPLY  places=20 changed=11 page_sha256=be871087444c92ba0e335d0cb7fa74339ddb6f39ebc79a567523692ec9c01a9b answers_sha256=044671cc63d7dcd4910e7a89c2708ad7ae23f43686badad6815efaead3a468ab unknown_commands=0
2026-12-03 15:03:48 UTC  DONE  all conditions hold
2026-12-03 15:05:43 UTC  DONE  all conditions hold
```
