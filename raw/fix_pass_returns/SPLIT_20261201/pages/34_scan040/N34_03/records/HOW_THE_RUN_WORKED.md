# How the run worked: N34_03_34_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_040

Page: cote 34, scan 40. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:00:38 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-01 18:01:45 UTC  CROP  P14 P14_c01.jpg scan_box=1097,559,1354,615 size=700x153
2026-12-01 18:01:45 UTC  CROP  P15 P15_c01.jpg scan_box=1195,639,1644,723 size=700x131
2026-12-01 18:01:45 UTC  CROP  P16 P16_c01.jpg scan_box=245,701,683,764 size=700x101
2026-12-01 18:01:46 UTC  CROP  P16 P16_c02.jpg scan_box=996,698,1419,760 size=700x103
2026-12-01 18:01:46 UTC  CROP  P18 P18_c01.jpg scan_box=882,945,1020,1008 size=700x320
2026-12-01 18:01:46 UTC  CROP  P22 P22_c01.jpg scan_box=605,1297,729,1374 size=700x435
2026-12-01 18:01:46 UTC  CROP  P22 P22_c02.jpg scan_box=728,1280,907,1413 size=700x520
2026-12-01 18:01:47 UTC  CROP  P37 P37_c01.jpg scan_box=215,1886,301,1991 size=573x700
2026-12-01 18:01:47 UTC  CROP  P37 P37_c02.jpg scan_box=280,1875,553,1994 size=700x305
2026-12-01 18:01:47 UTC  CROP  P38 P38_c01.jpg scan_box=693,1859,794,1933 size=700x513
2026-12-01 18:01:48 UTC  CROP  P40 P40_c01.jpg scan_box=598,1933,709,2012 size=700x498
2026-12-01 18:01:48 UTC  CROP  P43 P43_c01.jpg scan_box=274,2020,689,2088 size=700x115
2026-12-01 18:01:48 UTC  CROP  P44 P44_c01.jpg scan_box=1345,1954,1631,2024 size=700x171
2026-12-01 18:01:48 UTC  CROP  P45 P45_c01.jpg scan_box=41,1900,190,2063 size=640x700
2026-12-01 18:01:48 UTC  CROP  P46 P46_c01.jpg scan_box=11,1842,243,2113 size=599x700 on=page.jpg
2026-12-01 18:01:58 UTC  CROP  P44 P44_c02.jpg scan_box=1509,1941,1681,2060 size=700x484 on=page.jpg
2026-12-01 18:03:06 UTC  READINGS  places=11 letters=21 seen_sha256=13bfc8c52dfaffa7aa613e7f92e2e5ac19c779fb743b29c3825c76375b4a74b0
2026-12-01 18:04:53 UTC  APPLY  places=11 changed=8 page_sha256=ffbf41994ace4ec22f3a29f52fab7ca82f74c831f7fceb07600e3620bcd77b7e answers_sha256=86b183b410eb2be1fbc08c603c83c8b658fa50a43132c7de143501bfc7b1d76e unknown_commands=0
2026-12-01 18:04:53 UTC  DONE  all conditions hold
2026-12-01 18:16:02 UTC  APPLY  places=11 changed=8 page_sha256=ffbf41994ace4ec22f3a29f52fab7ca82f74c831f7fceb07600e3620bcd77b7e answers_sha256=712f15d868e36cbc81e6013b8dbfdaf214efef3ccae3d676c499f2bd975ad702 unknown_commands=0
2026-12-01 18:16:02 UTC  DONE  all conditions hold
2026-12-01 18:25:39 UTC  DONE  all conditions hold
```
