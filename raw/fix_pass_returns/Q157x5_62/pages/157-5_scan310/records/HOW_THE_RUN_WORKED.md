# How the run worked: Q157x5_62_157-5_310

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_62_157-5_310

Page: cote 157-5, scan 310. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:06 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=26
2026-12-03 15:14:25 UTC  CROP  P01 P01_c01.jpg scan_box=502,283,601,344 size=700x431
2026-12-03 15:14:26 UTC  CROP  P02 P02_c01.jpg scan_box=997,244,1270,319 size=700x192
2026-12-03 15:14:26 UTC  CROP  P04 P04_c01.jpg scan_box=1181,330,1493,427 size=700x218
2026-12-03 15:14:26 UTC  CROP  P04 P04_c02.jpg scan_box=779,331,894,418 size=700x530
2026-12-03 15:14:26 UTC  CROP  P06 P06_c01.jpg scan_box=481,686,704,774 size=700x276
2026-12-03 15:14:27 UTC  CROP  P08 P08_c01.jpg scan_box=493,926,603,1018 size=700x585
2026-12-03 15:14:27 UTC  CROP  P10 P10_c01.jpg scan_box=316,1126,468,1219 size=700x428
2026-12-03 15:14:27 UTC  CROP  P13 P13_c01.jpg scan_box=1367,957,1655,1163 size=700x501
2026-12-03 15:14:27 UTC  CROP  P16 P16_c01.jpg scan_box=767,1427,868,1521 size=700x651
2026-12-03 15:14:28 UTC  CROP  P17 P17_c01.jpg scan_box=1170,1373,1354,1474 size=700x384
2026-12-03 15:14:28 UTC  CROP  P18 P18_c01.jpg scan_box=464,1522,710,1652 size=700x370
2026-12-03 15:14:28 UTC  CROP  P19 P19_c01.jpg scan_box=1358,1458,1655,1552 size=700x222
2026-12-03 15:14:28 UTC  CROP  P20 P20_c01.jpg scan_box=1386,1559,1534,1654 size=700x449
2026-12-03 15:14:29 UTC  CROP  P21 P21_c01.jpg scan_box=738,1653,1246,1794 size=700x194
2026-12-03 15:14:29 UTC  CROP  P22 P22_c01.jpg scan_box=818,1982,1173,2082 size=700x197
2026-12-03 15:14:29 UTC  CROP  P23 P23_c01.jpg scan_box=659,2118,757,2184 size=700x471
2026-12-03 15:14:29 UTC  CROP  P25 P25_c01.jpg scan_box=1277,2160,1359,2237 size=700x657
2026-12-03 15:14:30 UTC  CROP  P27 P27_c01.jpg scan_box=23,1226,451,1922 size=430x700 on=page.jpg
2026-12-03 15:14:30 UTC  CROP  P28 P28_c01.jpg scan_box=1347,1677,1639,1924 size=700x592 on=G05
2026-12-03 15:16:31 UTC  READINGS  places=18 letters=18 seen_sha256=e761095990f0baeadea980bef4e73ec9e587d678a95b6a4d750b7e9c83ef51db
2026-12-03 15:18:06 UTC  CROP  P21 P21_c02.jpg scan_box=1052,1670,1233,1763 size=700x360
2026-12-03 15:18:06 UTC  CROP  P22 P22_c02.jpg scan_box=1143,1918,1367,2005 size=700x272
2026-12-03 15:18:06 UTC  CROP  X01 X01_c01.jpg scan_box=1054,1165,1366,1267 size=700x229 on=G03
2026-12-03 15:20:38 UTC  APPLY  places=18 changed=14 page_sha256=c04008aadd60561961c1c93b35db8a519ce1ec7d9e919f8929d5e88b7169de1a answers_sha256=90db027560541428a3545baa6c07822dbaeaea3d9e2834d13f0d9d3acaa4109f unknown_commands=0
2026-12-03 15:20:38 UTC  DONE  all conditions hold
```
