# How the run worked: Q157x5_58_157-5_290

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_58_157-5_290

Page: cote 157-5, scan 290. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:54 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=20
2026-12-03 15:17:52 UTC  CROP  P02 P02_c01.jpg scan_box=202,275,348,381 size=700x508
2026-12-03 15:17:52 UTC  CROP  P03 P03_c01.jpg scan_box=677,285,1193,360 size=700x102
2026-12-03 15:17:52 UTC  CROP  P04 P04_c01.jpg scan_box=195,480,393,556 size=700x269
2026-12-03 15:17:53 UTC  CROP  P05 P05_c01.jpg scan_box=466,549,621,642 size=700x420
2026-12-03 15:17:53 UTC  CROP  P06 P06_c01.jpg scan_box=662,562,750,627 size=700x517
2026-12-03 15:17:53 UTC  CROP  P07 P07_c01.jpg scan_box=1441,692,1614,786 size=700x380
2026-12-03 15:17:54 UTC  CROP  P11 P11_c01.jpg scan_box=374,1341,495,1467 size=672x700
2026-12-03 15:17:54 UTC  CROP  P19 P19_c01.jpg scan_box=774,2128,929,2268 size=700x632
2026-12-03 15:18:15 UTC  CROP  P21 P21_c01.jpg scan_box=22,267,246,449 size=700x569 on=G01
2026-12-03 15:18:52 UTC  READINGS  places=9 letters=9 seen_sha256=7ff93a98302dd197d7fc4675e01c26c7459c913bb9c365ef3f9129c88ea9f8a5
2026-12-03 15:20:33 UTC  CROP  P04 P04_c02.jpg scan_box=1359,311,1566,425 size=700x386
2026-12-03 15:20:33 UTC  CROP  P07 P07_c02.jpg scan_box=765,747,1367,869 size=700x142
2026-12-03 15:20:34 UTC  CROP  X01 X01_c01.jpg scan_box=640,80,744,134 size=700x363 on=G01
2026-12-03 15:20:34 UTC  CROP  X02 X02_c01.jpg scan_box=1511,782,1612,855 size=700x506 on=G02
2026-12-03 15:20:34 UTC  CROP  X03 X03_c01.jpg scan_box=335,1441,416,1501 size=700x519 on=G03
2026-12-03 15:20:35 UTC  CROP  X04 X04_c01.jpg scan_box=1332,2078,1437,2137 size=700x393 on=G03
2026-12-03 15:22:30 UTC  APPLY  places=9 changed=12 page_sha256=8cc56d2049ef6b826e93cafa8e16a3074b3e3d5475877a26d196c98bb383f159 answers_sha256=2e7db6236242e860ff9338811c42f9a53af463db1ccee8958f54e02cd3e25e26 unknown_commands=0
2026-12-03 15:22:30 UTC  DONE  all conditions hold
```
