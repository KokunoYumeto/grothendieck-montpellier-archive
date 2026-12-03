# How the run worked: Q157x4_58_157-4_292

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_58_157-4_292

Page: cote 157-4, scan 292. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:41 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=24
2026-12-03 16:08:41 UTC  CROP  P01 P01_c01.jpg scan_box=459,191,707,260 size=700x195
2026-12-03 16:08:42 UTC  CROP  P01 P01_c02.jpg scan_box=725,170,1135,261 size=700x155
2026-12-03 16:08:42 UTC  CROP  P03 P03_c01.jpg scan_box=595,369,720,421 size=700x291
2026-12-03 16:08:42 UTC  CROP  P05 P05_c01.jpg scan_box=1382,360,1490,410 size=700x324
2026-12-03 16:08:42 UTC  CROP  P06 P06_c01.jpg scan_box=245,644,665,764 size=700x200
2026-12-03 16:08:42 UTC  CROP  P07 P07_c01.jpg scan_box=679,617,1067,730 size=700x204
2026-12-03 16:08:43 UTC  CROP  P08 P08_c01.jpg scan_box=433,744,511,833 size=613x700
2026-12-03 16:08:43 UTC  CROP  P10 P10_c01.jpg scan_box=1175,651,1667,764 size=700x161
2026-12-03 16:08:43 UTC  CROP  P13 P13_c01.jpg scan_box=1118,912,1281,1053 size=700x606
2026-12-03 16:08:43 UTC  CROP  P14 P14_c01.jpg scan_box=289,1279,593,1407 size=700x295
2026-12-03 16:08:44 UTC  CROP  P17 P17_c01.jpg scan_box=870,1582,964,1649 size=700x499
2026-12-03 16:08:44 UTC  CROP  P20 P20_c01.jpg scan_box=1419,1812,1663,1909 size=700x278
2026-12-03 16:08:44 UTC  CROP  P21 P21_c01.jpg scan_box=458,2086,588,2173 size=700x468
2026-12-03 16:09:56 UTC  READINGS  places=12 letters=12 seen_sha256=4b09cf729b6a90cc48b3d1f7ad895675d78d0ef6c7daa3b16d6f68ec228f0b60
2026-12-03 16:11:08 UTC  CROP  P20 P20_c02.jpg scan_box=314,2000,612,2074 size=700x174 on=G04
2026-12-03 16:12:02 UTC  APPLY  places=12 changed=7 page_sha256=123cc91f43a7888bce613cf1a933f2b74a9b99ee45c59c15cfa3bf56e7780231 answers_sha256=51f6f9dae74264b7a0bc72973c84125cd53f73197dce01f64cf006c48515b163 unknown_commands=0
2026-12-03 16:12:02 UTC  DONE  all conditions hold
2026-12-03 16:29:30 UTC  DONE  all conditions hold
```
