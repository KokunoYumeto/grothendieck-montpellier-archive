# How the run worked: Q157x5_61_157-5_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_61_157-5_309

Page: cote 157-5, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:27 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=40
2026-12-03 15:37:20 UTC  CROP  P01 P01_c01.jpg scan_box=203,90,287,167 size=700x642
2026-12-03 15:37:20 UTC  CROP  P02 P02_c01.jpg scan_box=458,92,530,160 size=700x661
2026-12-03 15:37:21 UTC  CROP  P04 P04_c01.jpg scan_box=551,228,713,302 size=700x320
2026-12-03 15:37:21 UTC  CROP  P05 P05_c01.jpg scan_box=326,309,467,400 size=700x452
2026-12-03 15:37:21 UTC  CROP  P09 P09_c01.jpg scan_box=820,386,973,463 size=700x352
2026-12-03 15:37:22 UTC  CROP  P11 P11_c01.jpg scan_box=998,527,1344,621 size=700x190
2026-12-03 15:37:22 UTC  CROP  P14 P14_c01.jpg scan_box=1146,656,1284,741 size=700x431
2026-12-03 15:37:22 UTC  CROP  P15 P15_c01.jpg scan_box=1069,742,1168,823 size=700x573
2026-12-03 15:37:22 UTC  CROP  P23 P23_c01.jpg scan_box=514,1120,649,1203 size=700x430
2026-12-03 15:37:23 UTC  CROP  P27 P27_c01.jpg scan_box=1373,1017,1475,1113 size=700x659
2026-12-03 15:37:23 UTC  CROP  P28 P28_c01.jpg scan_box=1382,1053,1666,1127 size=700x182 on=G03
2026-12-03 15:37:23 UTC  CROP  P29 P29_c01.jpg scan_box=1311,1118,1566,1218 size=700x275
2026-12-03 15:37:24 UTC  CROP  P30 P30_c01.jpg scan_box=256,1193,415,1281 size=700x387
2026-12-03 15:37:24 UTC  CROP  P31 P31_c01.jpg scan_box=743,1213,1046,1413 size=700x462
2026-12-03 15:37:24 UTC  CROP  P31 P31_c02.jpg scan_box=1068,1221,1569,1320 size=700x138
2026-12-03 15:37:25 UTC  CROP  P32 P32_c01.jpg scan_box=985,1311,1433,1421 size=700x172
2026-12-03 15:37:25 UTC  CROP  P35 P35_c01.jpg scan_box=884,1771,984,1859 size=700x616
2026-12-03 15:37:25 UTC  CROP  P38 P38_c01.jpg scan_box=967,2057,1201,2148 size=700x272
2026-12-03 15:37:25 UTC  CROP  P42 P42_c01.jpg scan_box=34,727,491,1102 size=700x574 on=G02
2026-12-03 15:37:26 UTC  CROP  P43 P43_c01.jpg scan_box=23,1264,503,1863 size=561x700 on=page.jpg
2026-12-03 15:37:26 UTC  CROP  X01 X01_c01.jpg scan_box=1255,602,1449,692 size=700x325 on=G02
2026-12-03 15:37:27 UTC  CROP  X02 X02_c01.jpg scan_box=950,819,1222,914 size=700x244 on=G02
2026-12-03 15:39:09 UTC  READINGS  places=19 letters=19 seen_sha256=d5f27cb7032e21dd1983e8fa59cd695fd026754da7524d6ae6df5a5e1f752087
2026-12-03 15:41:08 UTC  CROP  X03 X03_c01.jpg scan_box=50,422,444,704 size=700x501 on=G01
2026-12-03 15:46:23 UTC  APPLY  places=19 changed=22 page_sha256=50512f76d4ffecb6d4939b5784816c09169b0756f16c56c59d038ab95e46fe81 answers_sha256=57515343a3a70792f97703a2cabdbc6f2051be7e7d0651e258b0250ec3fa2526 unknown_commands=0
2026-12-03 15:46:23 UTC  DONE  all conditions hold
2026-12-03 15:46:56 UTC  DONE  all conditions hold
```
