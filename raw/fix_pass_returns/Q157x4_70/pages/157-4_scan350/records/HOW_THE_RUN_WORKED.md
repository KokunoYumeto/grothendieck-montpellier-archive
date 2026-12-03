# How the run worked: Q157x4_70_157-4_350

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_70_157-4_350

Page: cote 157-4, scan 350. Written by tools/done.py from out/progress.log, 2026-12-03 16:09:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:40 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=13
2026-12-03 16:05:40 UTC  CROP  P01 P01_c01.jpg scan_box=906,60,1064,220 size=691x700
2026-12-03 16:05:40 UTC  CROP  P04 P04_c01.jpg scan_box=1229,467,1380,573 size=700x491
2026-12-03 16:05:40 UTC  CROP  P07 P07_c01.jpg scan_box=267,1353,655,1506 size=700x276
2026-12-03 16:05:41 UTC  CROP  P08 P08_c01.jpg scan_box=1014,1315,1448,1411 size=700x155
2026-12-03 16:05:41 UTC  CROP  P09 P09_c01.jpg scan_box=267,1528,580,1672 size=700x322
2026-12-03 16:05:41 UTC  CROP  P10 P10_c01.jpg scan_box=441,1674,746,1777 size=700x236
2026-12-03 16:05:41 UTC  CROP  P12 P12_c01.jpg scan_box=1003,1793,1138,1899 size=700x550
2026-12-03 16:05:42 UTC  CROP  P13 P13_c01.jpg scan_box=693,2243,963,2316 size=700x189
2026-12-03 16:05:42 UTC  CROP  P06 P06_c01.jpg scan_box=1388,880,1577,999 size=700x441 on=G03
2026-12-03 16:07:01 UTC  READINGS  places=8 letters=8 seen_sha256=6ba1874dbc76912bbc3e7f87c1c151b9cf491fe2d016417048218e05ffa6c8c7
2026-12-03 16:08:46 UTC  CROP  P13 P13_c02.jpg scan_box=952,2246,1111,2316 size=700x308
2026-12-03 16:08:46 UTC  CROP  X01 X01_c01.jpg scan_box=1018,1723,1089,1783 size=700x592 on=G04
2026-12-03 16:09:56 UTC  APPLY  places=8 changed=8 page_sha256=ceec81f0181b1868576a9e415495c67100e0381862941a0fecc674d4d7259323 answers_sha256=8d1020fa694a024d90c31750b58dfd39847397b2e484ced1567f72e11e39fbf1 unknown_commands=0
2026-12-03 16:09:57 UTC  DONE  all conditions hold
```
