# How the run worked: Q157x4_42_157-4_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_42_157-4_209

Page: cote 157-4, scan 209. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:52 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=20
2026-12-03 17:17:59 UTC  CROP  P01 P01_c01.jpg scan_box=1230,57,1353,146 size=700x507
2026-12-03 17:18:00 UTC  CROP  P03 P03_c01.jpg scan_box=612,413,898,647 size=700x573
2026-12-03 17:18:00 UTC  CROP  P03 P03_c02.jpg scan_box=1210,516,1489,617 size=700x253
2026-12-03 17:18:01 UTC  CROP  P07 P07_c01.jpg scan_box=275,998,831,1089 size=700x115
2026-12-03 17:18:01 UTC  CROP  P08 P08_c01.jpg scan_box=289,1133,484,1241 size=700x388
2026-12-03 17:18:02 UTC  CROP  P09 P09_c01.jpg scan_box=573,1287,943,1578 size=700x551
2026-12-03 17:18:02 UTC  CROP  P10 P10_c01.jpg scan_box=521,1591,926,1728 size=700x237
2026-12-03 17:18:03 UTC  CROP  P11 P11_c01.jpg scan_box=784,1728,1367,1873 size=700x174
2026-12-03 17:18:03 UTC  CROP  P11 P11_c02.jpg scan_box=1399,1703,1665,1850 size=700x387
2026-12-03 17:18:04 UTC  CROP  P13 P13_c01.jpg scan_box=1227,1972,1511,2081 size=700x269
2026-12-03 17:18:04 UTC  CROP  P15 P15_c01.jpg scan_box=518,2074,747,2216 size=700x434
2026-12-03 17:18:05 UTC  CROP  P21 P21_c01.jpg scan_box=20,1954,519,2354 size=700x561 on=G04
2026-12-03 17:18:06 UTC  CROP  P21 P21_c02.jpg scan_box=388,1854,911,2237 size=700x513 on=G04
2026-12-03 17:19:34 UTC  READINGS  places=10 letters=10 seen_sha256=89481c8c7208cb6b71dbcb5c5d499a52065bedc667f19e9f7c2b76e753e2c4e7
2026-12-03 17:21:17 UTC  CROP  X01 X01_c01.jpg scan_box=998,986,1097,1047 size=700x431 on=G03
2026-12-03 17:21:17 UTC  CROP  X02 X02_c01.jpg scan_box=813,2102,940,2199 size=700x535 on=G04
2026-12-03 17:22:56 UTC  APPLY  places=10 changed=9 page_sha256=46af258de92de56b2a70a5296dd46602fa8c33587568b327c7e0d0bd0f3785d2 answers_sha256=ce871b183383247b3c8c8a73f62caf06f81fea6cc43115ee64ce5c183a131497 unknown_commands=0
2026-12-03 17:22:57 UTC  DONE  all conditions hold
```
