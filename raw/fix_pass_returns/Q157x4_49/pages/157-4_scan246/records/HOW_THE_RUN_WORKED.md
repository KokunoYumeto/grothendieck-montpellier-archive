# How the run worked: Q157x4_49_157-4_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_49_157-4_246

Page: cote 157-4, scan 246. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:39 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 15:25:02 UTC  CROP  P01 P01_c01.jpg scan_box=592,74,875,157 size=700x205
2026-12-03 15:25:03 UTC  CROP  P02 P02_c01.jpg scan_box=482,189,641,259 size=700x308
2026-12-03 15:25:03 UTC  CROP  P03 P03_c01.jpg scan_box=630,142,880,269 size=700x356
2026-12-03 15:25:03 UTC  CROP  P05 P05_c01.jpg scan_box=1227,480,1611,531 size=700x93
2026-12-03 15:25:04 UTC  CROP  P08 P08_c01.jpg scan_box=1055,813,1312,920 size=700x291
2026-12-03 15:25:04 UTC  CROP  P09 P09_c01.jpg scan_box=259,1018,304,1078 size=525x700
2026-12-03 15:25:04 UTC  CROP  P12 P12_c01.jpg scan_box=1025,1261,1439,1372 size=700x188
2026-12-03 15:25:04 UTC  CROP  P13 P13_c01.jpg scan_box=268,1417,833,1525 size=700x134
2026-12-03 15:25:05 UTC  CROP  P14 P14_c01.jpg scan_box=626,1611,869,1827 size=700x622
2026-12-03 15:25:05 UTC  CROP  P14 P14_c02.jpg scan_box=681,1875,912,1970 size=700x288
2026-12-03 15:25:05 UTC  CROP  P18 P18_c01.jpg scan_box=554,2017,835,2133 size=700x289
2026-12-03 15:25:06 UTC  CROP  P20 P20_c01.jpg scan_box=289,2240,816,2337 size=700x129
2026-12-03 15:25:06 UTC  CROP  X01 X01_c01.jpg scan_box=1428,236,1581,301 size=700x297 on=G01
2026-12-03 15:27:22 UTC  READINGS  places=11 letters=11 seen_sha256=16c7de557a102ce32fa1c67e1fde39bb0a5e2ad614ea3eef29fc43cd4cf92205
2026-12-03 15:29:18 UTC  CROP  X02 X02_c01.jpg scan_box=663,575,814,786 size=501x700 on=G02
2026-12-03 15:29:18 UTC  CROP  X03 X03_c01.jpg scan_box=648,1050,1271,1161 size=700x125 on=G03
2026-12-03 15:29:19 UTC  CROP  X04 X04_c01.jpg scan_box=1367,1867,1581,1939 size=700x236 on=G05
2026-12-03 15:32:11 UTC  APPLY  places=11 changed=12 page_sha256=cf7ec852d994aa2764c0e062b9608b7e9d76eb8cb511221b436698f7c25aedfe answers_sha256=14f93cf2d35a9996342d14f681f5d81e9b4d620a97fd5102c573119f25170e86 unknown_commands=0
2026-12-03 15:32:11 UTC  DONE  all conditions hold
```
