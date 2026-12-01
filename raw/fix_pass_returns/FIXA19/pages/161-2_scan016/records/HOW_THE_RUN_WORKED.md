# How the run worked: FIXA19_161-2_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA19_161-2_016

Page: cote 161-2, scan 16. Written by tools/done.py from out/progress.log, 2026-12-01 11:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:57:20 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=7
2026-12-01 10:57:42 UTC  CROP  P01 P01_c01.jpg scan_box=472,247,1245,339 size=700x83
2026-12-01 10:57:42 UTC  CROP  P01 P01_c02.jpg scan_box=1335,403,1655,480 size=700x168
2026-12-01 10:57:42 UTC  CROP  P01 P01_c03.jpg scan_box=940,511,1173,587 size=700x228
2026-12-01 10:57:42 UTC  CROP  P02 P02_c01.jpg scan_box=302,593,757,686 size=700x143
2026-12-01 10:57:42 UTC  CROP  P02 P02_c02.jpg scan_box=1035,581,1290,643 size=700x170
2026-12-01 10:57:42 UTC  CROP  P02 P02_c03.jpg scan_box=448,645,768,726 size=700x177
2026-12-01 10:57:42 UTC  CROP  P03 P03_c01.jpg scan_box=282,798,493,900 size=700x338
2026-12-01 10:57:42 UTC  CROP  P03 P03_c02.jpg scan_box=1233,782,1585,916 size=700x266
2026-12-01 10:57:42 UTC  CROP  P03 P03_c03.jpg scan_box=572,967,832,1024 size=700x153
2026-12-01 10:57:43 UTC  CROP  P03 P03_c04.jpg scan_box=1300,965,1573,1018 size=700x136
2026-12-01 10:57:43 UTC  CROP  P03 P03_c05.jpg scan_box=310,1188,703,1267 size=700x141
2026-12-01 10:57:59 UTC  CROP  P05 P05_c01.jpg scan_box=569,1429,715,1490 size=700x292
2026-12-01 10:57:59 UTC  CROP  P05 P05_c02.jpg scan_box=1057,1473,1317,1521 size=700x129
2026-12-01 10:57:59 UTC  CROP  P05 P05_c03.jpg scan_box=807,1578,941,1643 size=700x340
2026-12-01 10:57:59 UTC  CROP  P05 P05_c04.jpg scan_box=1406,1530,1672,1589 size=700x155
2026-12-01 10:57:59 UTC  CROP  P05 P05_c05.jpg scan_box=690,1672,909,1719 size=700x150
2026-12-01 10:57:59 UTC  CROP  P05 P05_c06.jpg scan_box=993,1666,1201,1718 size=700x175
2026-12-01 10:57:59 UTC  CROP  P05 P05_c07.jpg scan_box=1205,1634,1362,1691 size=700x254
2026-12-01 10:57:59 UTC  CROP  P05 P05_c08.jpg scan_box=1369,1659,1489,1715 size=700x327
2026-12-01 10:57:59 UTC  CROP  P06 P06_c01.jpg scan_box=775,1702,969,1809 size=700x386
2026-12-01 10:57:59 UTC  CROP  P07 P07_c01.jpg scan_box=1129,1875,1324,1973 size=700x352
2026-12-01 10:58:00 UTC  CROP  P07 P07_c02.jpg scan_box=418,2023,807,2118 size=700x171
2026-12-01 10:58:00 UTC  CROP  P07 P07_c03.jpg scan_box=829,2026,1156,2109 size=700x178
2026-12-01 10:58:00 UTC  CROP  P07 P07_c04.jpg scan_box=406,2093,984,2182 size=700x108
2026-12-01 10:58:00 UTC  CROP  P08 P08_c01.jpg scan_box=47,754,264,865 size=700x358 on=page.jpg
2026-12-01 10:58:00 UTC  CROP  P09 P09_c01.jpg scan_box=23,1360,319,1702 size=606x700 on=page.jpg
2026-12-01 10:58:35 UTC  READINGS  places=9 letters=17 seen_sha256=c2f23c0a16a61dc1e54af8dc631dd32faf7b307a59b1e951e89d887c65b53dda
2026-12-01 10:58:44 UTC  CROP  P05 P05_c09.jpg scan_box=1273,1548,1700,1612 size=700x105
2026-12-01 10:59:50 UTC  APPLY  places=9 changed=6 page_sha256=ebabb13e8e11f7e3d370ede2f341d9786640f3127a3b8f37e4d669d6192bd90f answers_sha256=3a4af24407494fcc9325e40b8e76719a07f10c0faf33aaf5c9d5b5d5702701b5 unknown_commands=0
2026-12-01 11:00:10 UTC  APPLY  places=9 changed=6 page_sha256=ebabb13e8e11f7e3d370ede2f341d9786640f3127a3b8f37e4d669d6192bd90f answers_sha256=0cc6ae42b0dede721c5294615c9ab698430c46ab5587c9fbd2d66499e9942545 unknown_commands=0
2026-12-01 11:00:12 UTC  DONE  all conditions hold
2026-12-01 11:53:04 UTC  DONE  all conditions hold
2026-12-01 11:58:13 UTC  DONE  all conditions hold
```
