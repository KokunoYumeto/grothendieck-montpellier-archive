# How the run worked: P78_02_78_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_02_78_009

Page: cote 78, scan 9. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:39:06 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=31
2026-12-01 18:39:50 UTC  CROP  P02 P02_c01.jpg scan_box=283,199,399,260 size=700x368
2026-12-01 18:39:50 UTC  CROP  P03 P03_c01.jpg scan_box=1380,140,1490,255 size=670x700
2026-12-01 18:39:51 UTC  CROP  P04 P04_c01.jpg scan_box=1256,279,1577,367 size=700x192
2026-12-01 18:39:51 UTC  CROP  P05 P05_c01.jpg scan_box=715,399,1002,467 size=700x166
2026-12-01 18:39:52 UTC  CROP  P06 P06_c01.jpg scan_box=1187,501,1300,555 size=700x335
2026-12-01 18:39:52 UTC  CROP  P09 P09_c01.jpg scan_box=203,629,337,763 size=700x700
2026-12-01 18:39:53 UTC  CROP  P10 P10_c01.jpg scan_box=379,648,745,718 size=700x134
2026-12-01 18:39:53 UTC  CROP  P10 P10_c02.jpg scan_box=389,712,628,780 size=700x199
2026-12-01 18:39:53 UTC  CROP  P11 P11_c01.jpg scan_box=180,817,393,951 size=700x440
2026-12-01 18:39:54 UTC  CROP  P17 P17_c01.jpg scan_box=1167,1037,1396,1118 size=700x248
2026-12-01 18:39:54 UTC  CROP  P18 P18_c01.jpg scan_box=288,1167,599,1270 size=700x232
2026-12-01 18:39:54 UTC  CROP  P19 P19_c01.jpg scan_box=1128,1156,1326,1237 size=700x286
2026-12-01 18:39:55 UTC  CROP  P20 P20_c01.jpg scan_box=755,1283,1096,1371 size=700x181
2026-12-01 18:39:55 UTC  CROP  P21 P21_c01.jpg scan_box=842,1416,959,1490 size=700x443
2026-12-01 18:39:55 UTC  CROP  P22 P22_c01.jpg scan_box=1016,1385,1319,1497 size=700x259
2026-12-01 18:39:56 UTC  CROP  P23 P23_c01.jpg scan_box=790,1529,930,1603 size=700x370
2026-12-01 18:39:56 UTC  CROP  P25 P25_c01.jpg scan_box=331,1647,595,1748 size=700x268
2026-12-01 18:39:56 UTC  CROP  P26 P26_c01.jpg scan_box=918,1616,1314,1691 size=700x133
2026-12-01 18:39:57 UTC  CROP  P27 P27_c01.jpg scan_box=1304,1655,1599,1757 size=700x242
2026-12-01 18:39:57 UTC  CROP  P28 P28_c01.jpg scan_box=497,1861,776,1964 size=700x258
2026-12-01 18:39:57 UTC  CROP  P29 P29_c01.jpg scan_box=1192,1837,1335,1906 size=700x338
2026-12-01 18:39:57 UTC  CROP  P31 P31_c01.jpg scan_box=975,2162,1059,2215 size=700x442
2026-12-01 18:39:58 UTC  CROP  P32 P32_c01.jpg scan_box=11,2269,116,2357 size=700x587 on=page.jpg
2026-12-01 18:40:43 UTC  CROP  P22 P22_c02.jpg scan_box=1300,1381,1600,1476 size=700x222
2026-12-01 18:40:44 UTC  CROP  P09 P09_c02.jpg scan_box=153,617,340,813 size=668x700
2026-12-01 18:41:16 UTC  READINGS  places=22 letters=43 seen_sha256=297d817ce4c745ffd861afa2a490df6af6ef6a5f18d6c4f29637001d2082ae88
2026-12-01 18:43:11 UTC  APPLY  places=22 changed=8 page_sha256=82fa8d787a8d5efc55398dc2db0d4410262fe4694014e497200e72ccf5c02238 answers_sha256=e42bc9a207ea21d202e04206a22289186766ffc39fbabd0fc7f846e393ced9d9 unknown_commands=0
2026-12-01 18:43:11 UTC  DONE  all conditions hold
```
