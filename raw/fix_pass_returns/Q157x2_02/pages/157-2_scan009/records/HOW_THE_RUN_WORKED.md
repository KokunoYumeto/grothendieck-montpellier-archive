# How the run worked: Q157x2_02_157-2_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_02_157-2_009

Page: cote 157-2, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 17:11:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P03 (none (G01 x0.80)).

## The log

```
2026-12-03 17:07:11 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-03 17:08:07 UTC  CROP  P01 P01_c01.jpg scan_box=259,123,358,201 size=700x552
2026-12-03 17:08:08 UTC  CROP  P02 P02_c01.jpg scan_box=702,93,785,175 size=700x692
2026-12-03 17:08:08 UTC  CROP  P07 P07_c01.jpg scan_box=1463,257,1665,370 size=700x392
2026-12-03 17:08:08 UTC  CROP  P09 P09_c01.jpg scan_box=138,629,599,751 size=700x185
2026-12-03 17:08:08 UTC  CROP  P09 P09_c02.jpg scan_box=1262,599,1605,727 size=700x261
2026-12-03 17:08:08 UTC  CROP  P10 P10_c01.jpg scan_box=959,838,1192,913 size=700x225
2026-12-03 17:08:09 UTC  CROP  P11 P11_c01.jpg scan_box=1356,833,1508,925 size=700x424
2026-12-03 17:08:09 UTC  CROP  P12 P12_c01.jpg scan_box=240,918,619,1061 size=700x264
2026-12-03 17:08:09 UTC  CROP  P15 P15_c01.jpg scan_box=428,1644,614,1746 size=700x384
2026-12-03 17:08:09 UTC  CROP  P17 P17_c01.jpg scan_box=911,1831,1037,1909 size=700x433
2026-12-03 17:08:10 UTC  CROP  P18 P18_c01.jpg scan_box=571,2044,911,2170 size=700x259
2026-12-03 17:08:10 UTC  CROP  P18 P18_c02.jpg scan_box=1021,2024,1442,2169 size=700x241
2026-12-03 17:08:10 UTC  CROP  P14 P14_c01.jpg scan_box=1034,1313,1225,1415 size=700x374 on=G03
2026-12-03 17:09:18 UTC  READINGS  places=11 letters=11 seen_sha256=375e3a22cb4b8e28925f4f03f5b9028f9eeb3ee977c149390f88d8503a2de9d7
2026-12-03 17:10:11 UTC  CROP-REFUSED  P09 used=13 cap=13
2026-12-03 17:11:08 UTC  APPLY  places=11 changed=8 page_sha256=07350b0ee12dac28b3135f9eace80ee2650adca190ff51f2211c87c7ced0d90f answers_sha256=6dfdddea65919d381333b4dbfa6bb4b6034ab6ec5a7ba7ba0a1da5b31213d69f unknown_commands=0
2026-12-03 17:11:08 UTC  DONE  all conditions hold
```
