# How the run worked: Q149s_08_149_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_08_149_122

Page: cote 149, scan 122. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:51 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=15
2026-12-02 16:00:11 UTC  CROP  P01 P01_c01.jpg scan_box=341,85,721,167 size=700x151
2026-12-02 16:00:11 UTC  CROP  P05 P05_c01.jpg scan_box=1140,690,1659,864 size=700x235
2026-12-02 16:00:11 UTC  CROP  P09 P09_c01.jpg scan_box=940,1718,1382,1852 size=700x212 on=G05
2026-12-02 16:00:11 UTC  CROP  P10 P10_c01.jpg scan_box=589,1856,917,1998 size=700x303 on=G05
2026-12-02 16:00:12 UTC  CROP  P11 P11_c01.jpg scan_box=1216,1789,1576,1953 size=700x319 on=G05
2026-12-02 16:00:12 UTC  CROP  P12 P12_c01.jpg scan_box=563,1963,810,2063 size=700x283 on=G05
2026-12-02 16:00:12 UTC  CROP  P13 P13_c01.jpg scan_box=1168,1947,1304,2042 size=700x489 on=G05
2026-12-02 16:00:12 UTC  CROP  P14 P14_c01.jpg scan_box=286,2068,954,2200 size=700x138
2026-12-02 16:00:12 UTC  CROP  P15 P15_c01.jpg scan_box=684,2128,1358,2242 size=700x118
2026-12-02 16:00:12 UTC  CROP  X01 X01_c01.jpg scan_box=992,2207,1157,2313 size=700x450 on=G05
2026-12-02 16:01:32 UTC  CROP  P19 P19_c01.jpg scan_box=19,1140,321,1729 size=359x700 on=G04
2026-12-02 16:01:32 UTC  CROP  X02 X02_c01.jpg scan_box=1389,1940,1591,2065 size=700x433 on=G05
2026-12-02 16:02:46 UTC  READINGS  places=11 letters=20 seen_sha256=1ebf976a7e0ab439ac940ba3a3c3ce8826de5e5b8493df867d0f876c78eac9d3
2026-12-02 16:04:10 UTC  CROP  X01 X01_c02.jpg scan_box=1378,190,1508,261 size=700x382 on=G01
2026-12-02 16:05:54 UTC  APPLY  places=11 changed=4 page_sha256=57c20bfa6725e88b420f1ec266945d2d300867b3405ca534030c0c224a712870 answers_sha256=1a2ea968e482fc40963f0466327d754a83fdf01a5c12144ca4469310d1464340 unknown_commands=0
2026-12-02 16:05:54 UTC  DONE  all conditions hold
```
