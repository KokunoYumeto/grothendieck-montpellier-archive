# How the run worked: Q157x5_12_157-5_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_12_157-5_060

Page: cote 157-5, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:48 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=16
2026-12-03 15:53:47 UTC  CROP  P01 P01_c01.jpg scan_box=668,267,752,348 size=700x675
2026-12-03 15:53:48 UTC  CROP  P02 P02_c01.jpg scan_box=855,266,1045,337 size=700x262
2026-12-03 15:53:48 UTC  CROP  P07 P07_c01.jpg scan_box=666,539,1152,648 size=700x157
2026-12-03 15:53:48 UTC  CROP  P09 P09_c01.jpg scan_box=1080,744,1396,869 size=700x277
2026-12-03 15:53:48 UTC  CROP  P11 P11_c01.jpg scan_box=603,989,975,1110 size=700x228
2026-12-03 15:53:48 UTC  CROP  P12 P12_c01.jpg scan_box=623,1129,1073,1420 size=700x453
2026-12-03 15:53:49 UTC  CROP  P13 P13_c01.jpg scan_box=972,1530,1079,1614 size=700x550
2026-12-03 15:53:49 UTC  CROP  P16 P16_c01.jpg scan_box=386,1922,629,2324 size=423x700
2026-12-03 15:53:49 UTC  CROP  P16 P16_c02.jpg scan_box=650,1911,1026,2311 size=658x700
2026-12-03 15:53:49 UTC  CROP  X01 X01_c01.jpg scan_box=1023,856,1243,959 size=700x328 on=G02
2026-12-03 15:53:50 UTC  CROP  X02 X02_c01.jpg scan_box=256,1508,454,1594 size=700x304 on=G03
2026-12-03 15:54:54 UTC  CROP  P15 P15_c01.jpg scan_box=1005,1621,1127,1740 size=700x683
2026-12-03 15:55:41 UTC  READINGS  places=8 letters=8 seen_sha256=853276428fc9c955971bc95f783c2d119201703ef820ba68b9919d6dfe5798fe
2026-12-03 15:58:00 UTC  APPLY  places=8 changed=10 page_sha256=af01d436950973032d6306352cb740f5d030ab9515957e1c292222f8aa237bf8 answers_sha256=2086d1daa88ae65ef8392e610294f270fbe2dcd6adff4f0290f2ba492c20542b unknown_commands=0
2026-12-03 15:58:00 UTC  DONE  all conditions hold
```
