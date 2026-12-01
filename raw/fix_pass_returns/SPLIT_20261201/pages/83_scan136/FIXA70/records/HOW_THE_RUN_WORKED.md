# How the run worked: FIXA70_83_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_136

Page: cote 83, scan 136. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:48 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=11
2026-12-01 15:19:05 UTC  CROP  P01 P01_c01.jpg scan_box=283,86,418,178 size=700x477
2026-12-01 15:19:05 UTC  CROP  P03 P03_c01.jpg scan_box=670,152,920,230 size=700x218
2026-12-01 15:19:05 UTC  CROP  P04 P04_c01.jpg scan_box=1424,154,1607,234 size=700x306
2026-12-01 15:19:05 UTC  CROP  P05 P05_c01.jpg scan_box=283,339,670,459 size=700x217 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c02.jpg scan_box=658,331,989,439 size=700x228 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c03.jpg scan_box=981,311,1324,423 size=700x229 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c04.jpg scan_box=275,406,662,535 size=700x233 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c05.jpg scan_box=638,406,1129,547 size=700x201 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c06.jpg scan_box=382,510,722,694 size=700x379 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c07.jpg scan_box=582,506,909,614 size=700x231 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c08.jpg scan_box=725,618,873,786 size=617x700 on=page
2026-12-01 15:19:05 UTC  CROP  P05 P05_c09.jpg scan_box=901,566,1340,706 size=700x223 on=page
2026-12-01 15:19:05 UTC  CROP  P09 P09_c01.jpg scan_box=672,1316,776,1411 size=700x639
2026-12-01 15:19:05 UTC  CROP  P10 P10_c01.jpg scan_box=919,1307,1039,1402 size=700x554
2026-12-01 15:19:06 UTC  CROP  P13 P13_c01.jpg scan_box=281,1762,628,1854 size=700x186
2026-12-01 15:19:06 UTC  CROP  P14 P14_c01.jpg scan_box=668,1730,807,1832 size=700x514
2026-12-01 15:19:06 UTC  CROP  P14 P14_c02.jpg scan_box=921,1706,1318,1810 size=700x183
2026-12-01 15:19:06 UTC  CROP  P16 P16_c01.jpg scan_box=864,1835,1129,1932 size=700x256
2026-12-01 15:19:06 UTC  CROP  P19 P19_c01.jpg scan_box=301,2076,522,2175 size=700x314
2026-12-01 15:19:06 UTC  CROP  P21 P21_c01.jpg scan_box=1171,2218,1458,2309 size=700x222
2026-12-01 15:19:06 UTC  CROP  P22 P22_c01.jpg scan_box=16,1820,225,1986 size=700x556
2026-12-01 15:19:06 UTC  CROP  P22 P22_c02.jpg scan_box=31,1968,246,2198 size=654x700
2026-12-01 15:19:06 UTC  CROP  P22 P22_c03.jpg scan_box=88,2181,247,2288 size=700x471
2026-12-01 15:20:18 UTC  CROP  P05 P05_c10.jpg scan_box=323,570,594,702 size=700x341 on=page
2026-12-01 15:20:18 UTC  CROP  P22 P22_c04.jpg scan_box=103,1663,315,1887 size=662x700 on=page
2026-12-01 15:20:18 UTC  CROP  P22 P22_c05.jpg scan_box=143,1831,331,2043 size=621x700 on=page
2026-12-01 15:20:18 UTC  CROP  P22 P22_c06.jpg scan_box=27,2130,251,2306 size=700x550 on=page
2026-12-01 15:20:18 UTC  CROP  P05 P05_c11.jpg scan_box=418,371,618,471 size=700x350 on=page
2026-12-01 15:20:29 UTC  READINGS  places=12 letters=16 seen_sha256=2e06bffd5472809c150df4f2e6cfd40f128a69ebb71369a5a92420e2123644d1
2026-12-01 15:20:50 UTC  CROP  P05 P05_c12.jpg scan_box=757,343,1073,431 size=700x195 on=page
2026-12-01 15:20:50 UTC  CROP  P05 P05_c13.jpg scan_box=1180,562,1344,630 size=700x290 on=page
2026-12-01 15:20:50 UTC  CROP  P05 P05_c14.jpg scan_box=654,450,893,535 size=700x249 on=page
2026-12-01 15:20:50 UTC  CROP  P22 P22_c07.jpg scan_box=207,1807,351,1947 size=700x681 on=page
2026-12-01 15:21:44 UTC  APPLY  places=12 changed=3 page_sha256=d831437621a21c141ef0771884a82b462567bc1cf5fd3f085628bd18ea3bcf94 answers_sha256=585a7c2f7c045b45b0701c3f74cf97a778f142444b4b0c12ef2da0b5c93dde9f unknown_commands=0
2026-12-01 15:21:44 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
