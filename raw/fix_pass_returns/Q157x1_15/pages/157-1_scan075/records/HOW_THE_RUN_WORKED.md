# How the run worked: Q157x1_15_157-1_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_15_157-1_075

Page: cote 157-1, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 16:46:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:31:38 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 16:33:04 UTC  CROP  P02 P02_c01.jpg scan_box=837,94,942,150 size=700x373
2026-12-03 16:33:05 UTC  CROP  P03 P03_c01.jpg scan_box=1083,189,1352,249 size=700x156
2026-12-03 16:33:05 UTC  CROP  P04 P04_c01.jpg scan_box=578,295,664,370 size=700x610
2026-12-03 16:33:05 UTC  CROP  P08 P08_c01.jpg scan_box=651,606,899,693 size=700x246
2026-12-03 16:33:05 UTC  CROP  P11 P11_c01.jpg scan_box=945,1178,1349,1356 size=700x308
2026-12-03 16:33:06 UTC  CROP  P11 P11_c02.jpg scan_box=1265,1176,1662,1355 size=700x316
2026-12-03 16:33:06 UTC  CROP  P12 P12_c01.jpg scan_box=1487,1304,1665,1382 size=700x307
2026-12-03 16:33:06 UTC  CROP  P14 P14_c01.jpg scan_box=572,1945,705,2041 size=700x505
2026-12-03 16:33:06 UTC  CROP  P14 P14_c02.jpg scan_box=814,1933,1065,2022 size=700x248
2026-12-03 16:33:06 UTC  CROP  P16 P16_c01.jpg scan_box=727,2241,1212,2332 size=700x131
2026-12-03 16:33:07 UTC  CROP  P16 P16_c02.jpg scan_box=1326,2236,1665,2336 size=700x206
2026-12-03 16:33:07 UTC  CROP  P19 P19_c01.jpg scan_box=15,1217,312,1625 size=510x700 on=page.jpg
2026-12-03 16:33:07 UTC  CROP  P19 P19_c02.jpg scan_box=23,1205,583,1700 size=700x619 on=page.jpg
2026-12-03 16:35:37 UTC  READINGS  places=9 letters=9 seen_sha256=c4da9a3d4dbe79a6fe494c5f4ebcb3ea47aa13896aa553bf25729cf712a9db87
2026-12-03 16:37:55 UTC  CROP  X01 X01_c01.jpg scan_box=1022,2122,1226,2225 size=700x353 on=G04
2026-12-03 16:37:55 UTC  CROP  X02 X02_c01.jpg scan_box=1283,73,1488,158 size=700x290 on=G01
2026-12-03 16:39:59 UTC  APPLY  places=9 changed=9 page_sha256=7aa2a8d7fa8385f9b40da46939aac6dcf21d3ee1b68fac7a2dd7e91180f21cf3 answers_sha256=3e15b8714b862126d5ea2583a392801fa873ba274cbe21a11d193ab59de0e07c unknown_commands=0
2026-12-03 16:39:59 UTC  DONE  all conditions hold
2026-12-03 16:46:00 UTC  DONE  all conditions hold
```
