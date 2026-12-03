# How the run worked: Q157x5_94_157-5_471

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_94_157-5_471

Page: cote 157-5, scan 471. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:07 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=21
2026-12-03 16:13:21 UTC  CROP  P01 P01_c01.jpg scan_box=225,88,624,238 size=700x263
2026-12-03 16:13:22 UTC  CROP  P02 P02_c01.jpg scan_box=1394,85,1529,198 size=700x586
2026-12-03 16:13:22 UTC  CROP  P03 P03_c01.jpg scan_box=224,208,489,320 size=700x296
2026-12-03 16:13:22 UTC  CROP  P04 P04_c01.jpg scan_box=496,228,583,320 size=662x700
2026-12-03 16:13:22 UTC  CROP  P05 P05_c01.jpg scan_box=787,178,888,272 size=700x651
2026-12-03 16:13:22 UTC  CROP  P07 P07_c01.jpg scan_box=904,505,1069,669 size=700x696
2026-12-03 16:13:23 UTC  CROP  P09 P09_c01.jpg scan_box=498,884,628,1022 size=659x700
2026-12-03 16:13:23 UTC  CROP  P10 P10_c01.jpg scan_box=465,1087,822,1230 size=700x280
2026-12-03 16:13:23 UTC  CROP  P10 P10_c02.jpg scan_box=797,1149,1216,1267 size=700x197
2026-12-03 16:13:23 UTC  CROP  P10 P10_c03.jpg scan_box=1310,1122,1612,1279 size=700x364
2026-12-03 16:13:23 UTC  CROP  P11 P11_c01.jpg scan_box=233,1358,405,1464 size=700x431
2026-12-03 16:13:24 UTC  CROP  P12 P12_c01.jpg scan_box=330,1455,602,1541 size=700x221
2026-12-03 16:13:24 UTC  CROP  P15 P15_c01.jpg scan_box=658,1603,1468,1760 size=700x136
2026-12-03 16:13:24 UTC  CROP  P15 P15_c02.jpg scan_box=534,1688,1280,1823 size=700x127
2026-12-03 16:13:24 UTC  CROP  P19 P19_c01.jpg scan_box=1021,1937,1314,2064 size=700x303
2026-12-03 16:13:24 UTC  CROP  P20 P20_c01.jpg scan_box=585,2052,894,2221 size=700x383
2026-12-03 16:13:24 UTC  CROP  P21 P21_c01.jpg scan_box=1125,2148,1273,2237 size=700x421
2026-12-03 16:15:16 UTC  READINGS  places=14 letters=14 seen_sha256=040867ced4f821e89bfeb1fa654fc86f56502cac854c64db73c8ab1f055ea03b
2026-12-03 16:18:56 UTC  CROP  X01 X01_c01.jpg scan_box=409,2215,515,2284 size=700x456 on=G03
2026-12-03 16:20:09 UTC  APPLY  places=14 changed=12 page_sha256=bbc391ff1efdc7c6e9167f3f978508e7c69e9cd7f197cac9df8c7f38997a611f answers_sha256=0f337b4b39a6437884c6ac42a3d803d95c9046ff3e2b880dd96de5f43ce07445 unknown_commands=0
2026-12-03 16:20:09 UTC  DONE  all conditions hold
```
