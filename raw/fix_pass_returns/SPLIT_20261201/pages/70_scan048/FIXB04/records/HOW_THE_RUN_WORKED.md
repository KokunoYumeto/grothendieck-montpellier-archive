# How the run worked: FIXB04_70_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB04_70_048

Page: cote 70, scan 48. Written by tools/done.py from out/progress.log, 2026-12-01 15:49:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:45:26 UTC  PLACES  places=12 pictures=2 his=0 placed_by_map=12
2026-12-01 15:45:44 UTC  CROP  P01 P01_c01.jpg scan_box=671,56,1114,178 size=700x193
2026-12-01 15:45:44 UTC  CROP  P01 P01_c02.jpg scan_box=1095,64,1635,184 size=700x156
2026-12-01 15:45:44 UTC  CROP  P02 P02_c01.jpg scan_box=445,171,1027,287 size=700x140
2026-12-01 15:45:45 UTC  CROP  P02 P02_c02.jpg scan_box=1077,160,1363,281 size=700x296
2026-12-01 15:45:45 UTC  CROP  P03 P03_c01.jpg scan_box=565,297,689,434 size=634x700
2026-12-01 15:45:45 UTC  CROP  P04 P04_c01.jpg scan_box=319,421,702,516 size=700x174
2026-12-01 15:45:46 UTC  CROP  P05 P05_c01.jpg scan_box=876,403,963,526 size=495x700
2026-12-01 15:45:51 UTC  CROP  P07 P07_c01.jpg scan_box=1112,620,1233,752 size=642x700
2026-12-01 15:45:52 UTC  CROP  P09 P09_c01.jpg scan_box=708,746,1054,878 size=700x267
2026-12-01 15:45:52 UTC  CROP  P10 P10_c01.jpg scan_box=1152,741,1288,854 size=700x582
2026-12-01 15:45:52 UTC  CROP  P11 P11_c01.jpg scan_box=594,871,683,982 size=561x700
2026-12-01 15:45:53 UTC  CROP  P12 P12_c01.jpg scan_box=240,1004,352,1108 size=700x650
2026-12-01 15:45:53 UTC  CROP  P13 P13_c01.jpg scan_box=572,992,703,1088 size=700x513
2026-12-01 15:45:53 UTC  CROP  P15 P15_c01.jpg scan_box=626,1094,942,1208 size=700x253
2026-12-01 15:46:13 UTC  CROP  P09 P09_c02.jpg scan_box=804,788,889,881 size=640x700
2026-12-01 15:46:14 UTC  CROP  P03 P03_c02.jpg scan_box=575,332,690,420 size=700x536
2026-12-01 15:46:14 UTC  CROP  P01 P01_c03.jpg scan_box=1514,53,1641,175 size=700x672
2026-12-01 15:46:15 UTC  CROP  P07 P07_c02.jpg scan_box=1099,620,1213,747 size=628x700
2026-12-01 15:46:15 UTC  CROP  P15 P15_c02.jpg scan_box=634,1096,712,1187 size=600x700
2026-12-01 15:46:15 UTC  CROP  P01 P01_c04.jpg scan_box=1143,62,1424,174 size=700x279
2026-12-01 15:46:41 UTC  READINGS  places=12 letters=18 seen_sha256=2286bb2146dcb0ed87995a976f6207e60d51aa13c2246fabe6ed24ad9533c37a
2026-12-01 15:46:55 UTC  CROP  P02 P02_c03.jpg scan_box=1077,163,1194,269 size=700x634
2026-12-01 15:46:55 UTC  CROP  P09 P09_c03.jpg scan_box=771,782,879,881 size=700x642
2026-12-01 15:46:55 UTC  CROP  P07 P07_c03.jpg scan_box=1113,623,1236,747 size=694x700
2026-12-01 15:46:55 UTC  CROP  P15 P15_c03.jpg scan_box=804,1087,983,1223 size=700x532
2026-12-01 15:48:49 UTC  APPLY  places=12 changed=5 page_sha256=fe5042e926763da70f5c520c81d7d9d1b908543858c77b65bce166c8d3c250df answers_sha256=b6fa5f533811cb47818fa98091aa726e0fa0f52fd665f82395f58bed848f5a0e unknown_commands=0
2026-12-01 15:49:13 UTC  DONE  all conditions hold
2026-12-01 15:49:22 UTC  DONE  all conditions hold
```
