# How the run worked: Q57_30_57_173

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_30_57_173

Page: cote 57, scan 173. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:10 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=25
2026-12-03 15:02:45 UTC  CROP  P01 P01_c01.jpg scan_box=1184,3,1665,312 size=700x450 on=page.jpg
2026-12-03 15:02:45 UTC  CROP  P02 P02_c01.jpg scan_box=573,315,876,402 size=700x201
2026-12-03 15:02:45 UTC  CROP  P02 P02_c02.jpg scan_box=1035,316,1175,403 size=700x435
2026-12-03 15:02:46 UTC  CROP  P02 P02_c03.jpg scan_box=1231,316,1488,417 size=700x275
2026-12-03 15:02:46 UTC  CROP  P10 P10_c01.jpg scan_box=1204,1077,1421,1136 size=700x190
2026-12-03 15:02:46 UTC  CROP  P21 P21_c01.jpg scan_box=770,1739,1141,1845 size=700x200
2026-12-03 15:02:46 UTC  CROP  P23 P23_c01.jpg scan_box=1129,1991,1212,2068 size=700x649
2026-12-03 15:02:47 UTC  CROP  P26 P26_c01.jpg scan_box=14,963,213,1277 size=444x700
2026-12-03 15:02:47 UTC  CROP  P27 P27_c01.jpg scan_box=138,1011,460,1181 size=700x370
2026-12-03 15:02:47 UTC  CROP  P28 P28_c01.jpg scan_box=18,1245,237,1633 size=395x700
2026-12-03 15:02:47 UTC  CROP  P29 P29_c01.jpg scan_box=15,1610,312,1934 size=642x700 on=page.jpg
2026-12-03 15:02:47 UTC  CROP  P30 P30_c01.jpg scan_box=11,1899,350,2125 size=700x467 on=page.jpg
2026-12-03 15:04:08 UTC  READINGS  places=18 letters=34 seen_sha256=7fc8f4f32cfc7836de0d6ae1e2709e04b0c1c9b603550300d927449f204a015e
2026-12-03 15:05:57 UTC  CROP  P09 P09_c01.jpg scan_box=1300,1022,1501,1089 size=700x233
2026-12-03 15:05:57 UTC  CROP  P21 P21_c02.jpg scan_box=1138,1739,1535,1827 size=700x155
2026-12-03 15:05:57 UTC  CROP  X01 X01_c01.jpg scan_box=1331,591,1662,684 size=700x197 on=G02
2026-12-03 15:05:58 UTC  CROP  X02 X02_c01.jpg scan_box=372,1238,817,1334 size=700x151 on=G04
2026-12-03 15:05:58 UTC  CROP  X03 X03_c01.jpg scan_box=944,1350,1052,1431 size=700x525 on=G04
2026-12-03 15:05:58 UTC  CROP  X04 X04_c01.jpg scan_box=374,684,845,764 size=700x119 on=G03
2026-12-03 15:05:58 UTC  CROP  P26 P26_c02.jpg scan_box=1188,15,1669,312 size=700x432 on=page.jpg
2026-12-03 15:10:23 UTC  CROP  P29 P29_c02.jpg scan_box=129,1682,282,1820 size=700x631 on=page.jpg
2026-12-03 15:10:23 UTC  CROP  P30 P30_c02.jpg scan_box=38,1979,251,2125 size=700x480 on=page.jpg
2026-12-03 15:12:25 UTC  APPLY  places=18 changed=12 page_sha256=b8000ccc5b7ee9229c740c20519e05f8df7288f508da4033b429fe2865403900 answers_sha256=9ff27b26718d541854ccc8ff0820bd5df539e5ce990c2485f13e379b4769ec86 unknown_commands=0
2026-12-03 15:12:25 UTC  DONE  all conditions hold
2026-12-03 15:35:22 UTC  DONE  all conditions hold
```
