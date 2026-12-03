# How the run worked: Q156x9_19_156-9_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_19_156-9_092

Page: cote 156-9, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 14:10:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:04:36 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=21
2026-12-03 14:06:03 UTC  CROP  P01 P01_c01.jpg scan_box=1525,151,1677,345 size=548x700
2026-12-03 14:06:04 UTC  CROP  P01 P01_c02.jpg scan_box=692,139,1047,255 size=700x229
2026-12-03 14:06:04 UTC  CROP  P02 P02_c01.jpg scan_box=491,311,733,393 size=700x237
2026-12-03 14:06:05 UTC  CROP  P03 P03_c01.jpg scan_box=778,390,1025,478 size=700x249
2026-12-03 14:06:05 UTC  CROP  P04 P04_c01.jpg scan_box=300,467,771,573 size=700x158
2026-12-03 14:06:05 UTC  CROP  P05 P05_c01.jpg scan_box=1286,516,1382,638 size=551x700
2026-12-03 14:06:06 UTC  CROP  P05 P05_c02.jpg scan_box=1296,651,1394,730 size=700x564
2026-12-03 14:06:06 UTC  CROP  P06 P06_c01.jpg scan_box=1094,926,1448,1052 size=700x249
2026-12-03 14:06:07 UTC  CROP  P08 P08_c01.jpg scan_box=616,1128,1073,1221 size=700x142
2026-12-03 14:06:07 UTC  CROP  P09 P09_c01.jpg scan_box=488,1289,699,1375 size=700x285
2026-12-03 14:06:08 UTC  CROP  P10 P10_c01.jpg scan_box=1387,1530,1572,1638 size=700x409
2026-12-03 14:06:08 UTC  CROP  P13 P13_c01.jpg scan_box=1115,1632,1527,1744 size=700x190
2026-12-03 14:06:08 UTC  CROP  P15 P15_c01.jpg scan_box=1221,1833,1579,1921 size=700x172
2026-12-03 14:06:09 UTC  CROP  P16 P16_c01.jpg scan_box=1022,1918,1308,2025 size=700x262
2026-12-03 14:06:09 UTC  CROP  P17 P17_c01.jpg scan_box=232,2075,452,2154 size=700x251
2026-12-03 14:06:10 UTC  CROP  P18 P18_c01.jpg scan_box=513,2040,614,2111 size=700x492
2026-12-03 14:06:10 UTC  CROP  P19 P19_c01.jpg scan_box=1109,2023,1190,2076 size=700x458
2026-12-03 14:06:11 UTC  CROP  P21 P21_c01.jpg scan_box=658,2192,852,2289 size=700x350
2026-12-03 14:06:11 UTC  CROP  P21 P21_c02.jpg scan_box=1271,2136,1596,2349 size=700x459
2026-12-03 14:07:12 UTC  READINGS  places=16 letters=29 seen_sha256=214899a71b5500502da12f3a095b3847bd6e7ce8f97de9d8d33a969558f257fa
2026-12-03 14:08:38 UTC  CROP  P05 P05_c03.jpg scan_box=1370,584,1462,674 size=700x685
2026-12-03 14:08:38 UTC  CROP  P05 P05_c04.jpg scan_box=1369,682,1469,754 size=700x504
2026-12-03 14:10:01 UTC  APPLY  places=16 changed=6 page_sha256=e03d4b8dc82e641edc63d0ff957552fd434ffa786e0cbbb89a0e11b771df4ddb answers_sha256=6e1421b1a7a91edaa9b766d0e479ea72fa0e82327a0556637fca001402b192f4 unknown_commands=0
2026-12-03 14:10:01 UTC  DONE  all conditions hold
```
