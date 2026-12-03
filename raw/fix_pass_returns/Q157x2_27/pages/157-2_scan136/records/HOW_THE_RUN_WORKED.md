# How the run worked: Q157x2_27_157-2_136

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_27_157-2_136

Page: cote 157-2, scan 136. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:31 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=38
2026-12-03 15:29:54 UTC  CROP  P01 P01_c01.jpg scan_box=344,76,453,142 size=700x424
2026-12-03 15:29:54 UTC  CROP  P03 P03_c01.jpg scan_box=494,204,798,298 size=700x216
2026-12-03 15:29:54 UTC  CROP  P03 P03_c02.jpg scan_box=989,205,1134,307 size=700x492
2026-12-03 15:29:55 UTC  CROP  P07 P07_c01.jpg scan_box=501,447,647,510 size=700x302
2026-12-03 15:29:55 UTC  CROP  P12 P12_c01.jpg scan_box=1378,509,1509,593 size=700x449
2026-12-03 15:29:55 UTC  CROP  P13 P13_c01.jpg scan_box=347,628,455,733 size=700x681
2026-12-03 15:29:56 UTC  CROP  P14 P14_c01.jpg scan_box=1484,826,1584,908 size=700x574
2026-12-03 15:29:56 UTC  CROP  P17 P17_c01.jpg scan_box=649,1021,785,1083 size=700x319
2026-12-03 15:29:56 UTC  CROP  P18 P18_c01.jpg scan_box=1427,960,1548,1048 size=700x509 on=G02
2026-12-03 15:29:56 UTC  CROP  P19 P19_c01.jpg scan_box=1538,961,1626,1039 size=700x620 on=G02
2026-12-03 15:29:57 UTC  CROP  P20 P20_c01.jpg scan_box=623,1084,1011,1164 size=700x144 on=G02
2026-12-03 15:29:57 UTC  CROP  P21 P21_c01.jpg scan_box=1229,1063,1367,1134 size=700x360 on=G02
2026-12-03 15:29:57 UTC  CROP  P27 P27_c01.jpg scan_box=236,1612,389,1685 size=700x334 on=G04
2026-12-03 15:29:57 UTC  CROP  P32 P32_c01.jpg scan_box=890,1817,1292,1906 size=700x155
2026-12-03 15:29:58 UTC  CROP  P34 P34_c01.jpg scan_box=541,1972,1174,2054 size=700x91
2026-12-03 15:29:58 UTC  CROP  P39 P39_c01.jpg scan_box=7,111,463,622 size=625x700 on=page.jpg
2026-12-03 15:29:58 UTC  CROP  P39 P39_c02.jpg scan_box=3,522,427,1005 size=614x700 on=page.jpg
2026-12-03 15:29:58 UTC  CROP  P40 P40_c01.jpg scan_box=25,1853,514,2360 size=675x700 on=G04
2026-12-03 15:32:27 UTC  READINGS  places=16 letters=16 seen_sha256=6da0c92c31ad8c8d006fe88c2d82734531143bf32c9da36691146bed18043f5c
2026-12-03 15:36:15 UTC  APPLY  places=16 changed=12 page_sha256=2f1ba4c34b9a6ebeb4f5de0cc2c7c14bc83e2efb94e379a0e9136353c43145e2 answers_sha256=99b20db9bc12c0eca1db5c3834ba0d62b5ad4d9d4ea15baf609fb7a1bcab9100 unknown_commands=0
2026-12-03 15:36:15 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
