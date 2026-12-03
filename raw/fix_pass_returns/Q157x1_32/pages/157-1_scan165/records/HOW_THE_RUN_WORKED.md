# How the run worked: Q157x1_32_157-1_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_32_157-1_165

Page: cote 157-1, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:11 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=31
2026-12-03 15:50:46 UTC  CROP  P01 P01_c01.jpg scan_box=1234,73,1353,163 size=700x529
2026-12-03 15:50:46 UTC  CROP  P06 P06_c01.jpg scan_box=1175,303,1275,371 size=700x476
2026-12-03 15:50:46 UTC  CROP  P11 P11_c01.jpg scan_box=985,459,1239,518 size=700x163
2026-12-03 15:50:46 UTC  CROP  P12 P12_c01.jpg scan_box=376,579,468,642 size=700x479
2026-12-03 15:50:47 UTC  CROP  P13 P13_c01.jpg scan_box=655,546,1046,619 size=700x131
2026-12-03 15:50:47 UTC  CROP  P18 P18_c01.jpg scan_box=421,985,597,1070 size=700x338
2026-12-03 15:50:47 UTC  CROP  P23 P23_c01.jpg scan_box=358,1378,500,1460 size=700x404
2026-12-03 15:50:47 UTC  CROP  P29 P29_c01.jpg scan_box=841,1920,980,2019 size=700x499
2026-12-03 15:50:47 UTC  CROP  P30 P30_c01.jpg scan_box=1218,1816,1564,1916 size=700x202
2026-12-03 15:50:48 UTC  CROP  P31 P31_c01.jpg scan_box=1124,2221,1241,2321 size=700x598
2026-12-03 15:50:48 UTC  CROP  P31 P31_c02.jpg scan_box=917,2155,1008,2230 size=700x577
2026-12-03 15:50:48 UTC  CROP  P32 P32_c01.jpg scan_box=1317,2064,1629,2231 size=700x375 on=G05
2026-12-03 15:51:36 UTC  CROP  P18 P18_c02.jpg scan_box=1244,840,1415,924 size=700x344
2026-12-03 15:51:36 UTC  CROP  P31 P31_c03.jpg scan_box=919,2231,1039,2330 size=700x578 on=G05
2026-12-03 15:52:08 UTC  READINGS  places=11 letters=11 seen_sha256=9064dfb534682a546f5425247e641602c04a7d617e336ace24f25a01a73bfcfa
2026-12-03 15:54:28 UTC  CROP  X01 X01_c01.jpg scan_box=1379,1639,1581,1763 size=700x430 on=G04
2026-12-03 15:54:28 UTC  CROP  X02 X02_c01.jpg scan_box=507,630,769,715 size=700x227 on=G02
2026-12-03 15:57:08 UTC  APPLY  places=11 changed=11 page_sha256=f459988eee18bda46b1f431fb9bbadb7c3b9a45c218d25ac2b9a06bc4fe9bc4c answers_sha256=230857d851bfc45461f6beda65004d270fe0843513d0ec4b6282b015f90661a5 unknown_commands=0
2026-12-03 15:57:08 UTC  DONE  all conditions hold
2026-12-03 15:57:43 UTC  DONE  all conditions hold
```
