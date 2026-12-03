# How the run worked: Q157x5a_22_157-5_637

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_22_157-5_637

Page: cote 157-5, scan 637. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:06 UTC.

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
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:11 UTC  PLACES  places=16 pictures=10 his=0 placed_by_map=25
2026-12-03 15:50:25 UTC  CROP  P01 P01_c01.jpg scan_box=770,16,847,71 size=700x500
2026-12-03 15:50:25 UTC  CROP  P02 P02_c01.jpg scan_box=860,201,1026,286 size=700x358
2026-12-03 15:50:26 UTC  CROP  P03 P03_c01.jpg scan_box=548,313,1138,408 size=700x113
2026-12-03 15:50:26 UTC  CROP  P04 P04_c01.jpg scan_box=1158,325,1262,434 size=668x700
2026-12-03 15:50:27 UTC  CROP  P05 P05_c01.jpg scan_box=482,446,704,528 size=700x259
2026-12-03 15:50:27 UTC  CROP  P06 P06_c01.jpg scan_box=1298,440,1662,543 size=700x198
2026-12-03 15:50:27 UTC  CROP  P17 P17_c01.jpg scan_box=291,1691,446,1773 size=700x370
2026-12-03 15:50:28 UTC  CROP  P18 P18_c01.jpg scan_box=261,1812,468,1920 size=700x365
2026-12-03 15:50:28 UTC  CROP  P19 P19_c01.jpg scan_box=985,1914,1181,1998 size=700x300
2026-12-03 15:50:28 UTC  CROP  P22 P22_c01.jpg scan_box=670,2077,758,2144 size=700x533 on=G08
2026-12-03 15:50:29 UTC  CROP  P23 P23_c01.jpg scan_box=757,2029,951,2137 size=700x390
2026-12-03 15:50:29 UTC  CROP  P26 P26_c01.jpg scan_box=567,3,1155,471 size=700x557 on=page.jpg
2026-12-03 15:50:29 UTC  CROP  P27 P27_c01.jpg scan_box=15,768,487,1037 size=700x399 on=M01
2026-12-03 15:50:30 UTC  CROP  P28 P28_c01.jpg scan_box=1154,969,1662,1612 size=553x700 on=page.jpg
2026-12-03 15:50:30 UTC  CROP  P29 P29_c01.jpg scan_box=53,1183,445,1582 size=688x700
2026-12-03 15:50:30 UTC  CROP  P30 P30_c01.jpg scan_box=19,1906,261,2124 size=700x631
2026-12-03 15:52:09 UTC  CROP  P26 P26_c02.jpg scan_box=15,251,599,822 size=700x684 on=page.jpg
2026-12-03 15:52:10 UTC  CROP  X01 X01_c01.jpg scan_box=942,1327,1049,1378 size=700x334 on=G06
2026-12-03 15:53:28 UTC  READINGS  places=16 letters=16 seen_sha256=036febc55b9c9f9ae1f376f7bb765a4742755d2d5a8fe0103aeb5a816b841b4f
2026-12-03 15:59:06 UTC  APPLY  places=16 changed=15 page_sha256=9d7ae7b92a2fc5ec5bdfee3a03b2061a1da16ccddf313da8cbbceae71ecfb035 answers_sha256=d91a666faf1518978be7406747f6670644b7084112a346c5090b7185f8f2f32b unknown_commands=0
2026-12-03 15:59:06 UTC  DONE  all conditions hold
```
