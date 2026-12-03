# How the run worked: Q157x4_42_157-4_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_42_157-4_213

Page: cote 157-4, scan 213. Written by tools/done.py from out/progress.log, 2026-12-03 17:44:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:31:58 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=30
2026-12-03 17:33:40 UTC  CROP  P03 P03_c01.jpg scan_box=262,178,866,306 size=700x148
2026-12-03 17:33:41 UTC  CROP  P05 P05_c01.jpg scan_box=337,365,562,468 size=700x320
2026-12-03 17:33:41 UTC  CROP  P07 P07_c01.jpg scan_box=596,463,791,532 size=700x248
2026-12-03 17:33:41 UTC  CROP  P08 P08_c01.jpg scan_box=909,488,1077,579 size=700x379
2026-12-03 17:33:42 UTC  CROP  P10 P10_c01.jpg scan_box=1573,503,1666,645 size=458x700
2026-12-03 17:33:42 UTC  CROP  P11 P11_c01.jpg scan_box=563,571,940,688 size=700x217
2026-12-03 17:33:43 UTC  CROP  P12 P12_c01.jpg scan_box=275,686,825,857 size=700x218
2026-12-03 17:33:43 UTC  CROP  P13 P13_c01.jpg scan_box=1193,507,1581,645 size=700x249
2026-12-03 17:33:44 UTC  CROP  P14 P14_c01.jpg scan_box=1071,762,1645,889 size=700x155
2026-12-03 17:33:44 UTC  CROP  P20 P20_c01.jpg scan_box=263,1031,832,1168 size=700x169
2026-12-03 17:33:45 UTC  CROP  P26 P26_c01.jpg scan_box=877,1726,961,1797 size=700x592
2026-12-03 17:33:45 UTC  CROP  P29 P29_c01.jpg scan_box=664,1911,812,1976 size=700x307 on=G04
2026-12-03 17:33:46 UTC  CROP  P31 P31_c01.jpg scan_box=49,456,461,807 size=700x596 on=G01
2026-12-03 17:33:46 UTC  CROP  P31 P31_c02.jpg scan_box=181,156,609,596 size=681x700 on=G01
2026-12-03 17:35:24 UTC  CROP  P13 P13_c02.jpg scan_box=1224,488,1370,598 size=700x527 on=G01
2026-12-03 17:35:59 UTC  READINGS  places=13 letters=13 seen_sha256=6ae5ad59496bdbe8856f71d86ab1008a60525de466ae3fa234b3b7b3153876fe
2026-12-03 17:40:44 UTC  CROP  X01 X01_c01.jpg scan_box=1377,699,1648,866 size=700x431 on=G02
2026-12-03 17:40:45 UTC  CROP  X02 X02_c01.jpg scan_box=269,1912,603,2023 size=700x233 on=G04
2026-12-03 17:44:03 UTC  APPLY  places=13 changed=9 page_sha256=27b5cf6b7ba14d32ec59a5b6e2bacc8d73f8bc40f6f948c883b47382f6cef93e answers_sha256=f389bb3fcb3c733c10b0755fbb4709e2d47765b80e62efac5e51c26dc0716302 unknown_commands=0
2026-12-03 17:44:03 UTC  DONE  all conditions hold
2026-12-03 17:44:30 UTC  DONE  all conditions hold
```
