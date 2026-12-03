# How the run worked: Q157x1_42_157-1_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_42_157-1_213

Page: cote 157-1, scan 213. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:52 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=8
2026-12-03 15:55:00 UTC  CROP  P01 P01_c01.jpg scan_box=1141,166,1321,286 size=700x467
2026-12-03 15:55:00 UTC  CROP  P03 P03_c01.jpg scan_box=1061,514,1360,650 size=700x318
2026-12-03 15:55:00 UTC  CROP  P03 P03_c02.jpg scan_box=1209,570,1662,769 size=700x308
2026-12-03 15:55:00 UTC  CROP  P04 P04_c01.jpg scan_box=533,721,645,797 size=700x475
2026-12-03 15:55:00 UTC  CROP  P05 P05_c01.jpg scan_box=431,831,562,902 size=700x379
2026-12-03 15:55:01 UTC  CROP  P06 P06_c01.jpg scan_box=1099,847,1261,971 size=700x536
2026-12-03 15:55:01 UTC  CROP  P08 P08_c01.jpg scan_box=717,1715,972,1831 size=700x318
2026-12-03 15:55:01 UTC  CROP  P08 P08_c02.jpg scan_box=1219,1658,1449,1763 size=700x320
2026-12-03 15:55:01 UTC  CROP  P09 P09_c01.jpg scan_box=15,654,228,1046 size=380x700 on=page.jpg
2026-12-03 15:55:01 UTC  CROP  X01 X01_c01.jpg scan_box=647,1194,968,1315 size=700x264 on=G03
2026-12-03 15:57:48 UTC  READINGS  places=7 letters=7 seen_sha256=c93346f5549a76f9a0c95051260be2d01562e20df48950d5bc574e868663e3f4
2026-12-03 16:00:31 UTC  APPLY  places=7 changed=8 page_sha256=af9a2533e891f523cd3d777eb468dc5b3a0bf703e8be7a054fe71b8fc002781a answers_sha256=6f32dc3ca5100803a47bb0750236574b99de3b4798a1281546b920b71b2b45bd unknown_commands=0
2026-12-03 16:00:31 UTC  DONE  all conditions hold
```
