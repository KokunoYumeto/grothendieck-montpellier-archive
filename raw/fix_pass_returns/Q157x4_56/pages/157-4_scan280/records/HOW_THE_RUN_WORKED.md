# How the run worked: Q157x4_56_157-4_280

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_56_157-4_280

Page: cote 157-4, scan 280. Written by tools/done.py from out/progress.log, 2026-12-03 16:11:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:33 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=23
2026-12-03 16:07:11 UTC  CROP  P01 P01_c01.jpg scan_box=517,89,617,197 size=648x700
2026-12-03 16:07:12 UTC  CROP  P03 P03_c01.jpg scan_box=700,260,1090,346 size=700x154
2026-12-03 16:07:12 UTC  CROP  P03 P03_c02.jpg scan_box=1118,226,1574,347 size=700x186
2026-12-03 16:07:12 UTC  CROP  P04 P04_c01.jpg scan_box=1415,340,1475,407 size=627x700
2026-12-03 16:07:12 UTC  CROP  P09 P09_c01.jpg scan_box=484,1395,1108,1547 size=700x171
2026-12-03 16:07:13 UTC  CROP  P12 P12_c01.jpg scan_box=1157,1483,1308,1574 size=700x422
2026-12-03 16:07:13 UTC  CROP  P16 P16_c01.jpg scan_box=365,1898,479,1974 size=700x467
2026-12-03 16:07:13 UTC  CROP  P19 P19_c01.jpg scan_box=942,1842,1494,1952 size=700x139
2026-12-03 16:07:13 UTC  CROP  P21 P21_c01.jpg scan_box=1421,1909,1562,1991 size=700x407
2026-12-03 16:07:14 UTC  CROP  P22 P22_c01.jpg scan_box=350,2090,679,2220 size=700x277
2026-12-03 16:07:14 UTC  CROP  P22 P22_c02.jpg scan_box=680,2081,878,2180 size=700x350
2026-12-03 16:08:40 UTC  READINGS  places=9 letters=9 seen_sha256=4a0ca288f7a9773ba2f3d99beb640a2a74e3ff94772e94ea634497e7aae54927
2026-12-03 16:10:25 UTC  CROP  P22 P22_c03.jpg scan_box=350,2121,478,2215 size=700x514 on=G04
2026-12-03 16:11:21 UTC  APPLY  places=9 changed=7 page_sha256=4ed05775c825142f28864b2293383c233af265ace7d71d88f85f0ae063d2eb29 answers_sha256=aa38de6a7b7bfc453c1632bed80e96936342e7471647c3ebf5f11bf783cbcb62 unknown_commands=0
2026-12-03 16:11:22 UTC  DONE  all conditions hold
```
