# How the run worked: Q157x5_85_157-5_426

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_85_157-5_426

Page: cote 157-5, scan 426. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:54 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=30
2026-12-03 15:47:59 UTC  CROP  P02 P02_c01.jpg scan_box=1086,57,1186,136 size=700x553
2026-12-03 15:47:59 UTC  CROP  P05 P05_c01.jpg scan_box=777,407,851,488 size=640x700
2026-12-03 15:48:00 UTC  CROP  P13 P13_c01.jpg scan_box=1331,964,1665,1076 size=700x235
2026-12-03 15:48:00 UTC  CROP  P14 P14_c01.jpg scan_box=1403,1182,1630,1309 size=700x392
2026-12-03 15:48:00 UTC  CROP  P18 P18_c01.jpg scan_box=266,1609,388,1748 size=614x700
2026-12-03 15:48:00 UTC  CROP  P20 P20_c01.jpg scan_box=829,1701,1229,1884 size=700x320
2026-12-03 15:48:01 UTC  CROP  P21 P21_c01.jpg scan_box=323,2035,477,2127 size=700x418
2026-12-03 15:48:01 UTC  CROP  P26 P26_c01.jpg scan_box=314,2198,429,2284 size=700x523
2026-12-03 15:48:01 UTC  CROP  P28 P28_c01.jpg scan_box=1421,2080,1537,2173 size=700x561
2026-12-03 15:48:01 UTC  CROP  P30 P30_c01.jpg scan_box=689,2272,1108,2356 size=700x140 on=page.jpg
2026-12-03 15:48:02 UTC  CROP  P30 P30_c02.jpg scan_box=1275,2188,1662,2352 size=700x297 on=page.jpg
2026-12-03 15:48:02 UTC  CROP  X01 X01_c01.jpg scan_box=897,981,993,1048 size=700x489 on=G03
2026-12-03 15:49:18 UTC  READINGS  places=10 letters=10 seen_sha256=d2e9f56f5513f136792ab3b938d571e70b239338b4ce55b6a949894d7d1018a2
2026-12-03 15:51:11 UTC  APPLY  places=10 changed=9 page_sha256=cca32dbbdadce779e4535efb0acccd89a6c20f5e2e3dc4cfedba28e0a57ab8c7 answers_sha256=856a1d16efcf510b5fc0fa7d5e11bf53f7dddf2b7ab5a72975e639c1b9489d38 unknown_commands=0
2026-12-03 15:51:12 UTC  DONE  all conditions hold
2026-12-03 15:58:02 UTC  APPLY  places=10 changed=9 page_sha256=ee9a5f40b6181107e1a203161294d1c8facf4a94a5b8ad5f5d0fa5fc81f2d8fc answers_sha256=ebfdb82b5c6d343f01e5d9e8d97f041615bab4762760ab0484cbb405903ca6fa unknown_commands=0
2026-12-03 15:58:02 UTC  DONE  all conditions hold
```
