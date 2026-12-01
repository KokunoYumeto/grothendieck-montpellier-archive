# How the run worked: FIXA70_83_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA70_83_134

Page: cote 83, scan 134. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:13:27 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-01 15:13:42 UTC  CROP  P01 P01_c01.jpg scan_box=303,47,540,115 size=700x201
2026-12-01 15:13:42 UTC  CROP  P01 P01_c02.jpg scan_box=548,48,771,116 size=700x213
2026-12-01 15:13:42 UTC  CROP  P03 P03_c01.jpg scan_box=703,329,1053,415 size=700x172
2026-12-01 15:13:42 UTC  CROP  P05 P05_c01.jpg scan_box=413,675,597,761 size=700x327
2026-12-01 15:13:42 UTC  CROP  P07 P07_c01.jpg scan_box=372,781,489,891 size=700x658
2026-12-01 15:13:42 UTC  CROP  P08 P08_c01.jpg scan_box=460,879,577,981 size=700x610
2026-12-01 15:13:43 UTC  CROP  P09 P09_c01.jpg scan_box=599,872,874,983 size=700x283
2026-12-01 15:13:43 UTC  CROP  P10 P10_c01.jpg scan_box=358,1346,1008,1461 size=700x124
2026-12-01 15:13:43 UTC  CROP  P11 P11_c01.jpg scan_box=1109,1338,1216,1445 size=700x700
2026-12-01 15:13:43 UTC  CROP  P12 P12_c01.jpg scan_box=269,1463,946,1605 size=700x147
2026-12-01 15:13:43 UTC  CROP  P12 P12_c02.jpg scan_box=260,1600,926,1695 size=700x100
2026-12-01 15:13:43 UTC  CROP  P12 P12_c03.jpg scan_box=975,1597,1611,1690 size=700x102
2026-12-01 15:13:43 UTC  CROP  P12 P12_c04.jpg scan_box=823,1671,1068,1770 size=700x283
2026-12-01 15:13:43 UTC  CROP  P12 P12_c05.jpg scan_box=797,1785,1339,1881 size=700x124
2026-12-01 15:13:44 UTC  CROP  P13 P13_c01.jpg scan_box=795,2079,1071,2172 size=700x236
2026-12-01 15:13:44 UTC  CROP  P13 P13_c02.jpg scan_box=1028,2071,1286,2168 size=700x263
2026-12-01 15:14:13 UTC  READINGS  places=10 letters=15 seen_sha256=24e2d2b36f0f9ed8abe27c76de3ded1cb857f07e88d1473907ce9ffc70f319a2
2026-12-01 15:14:32 UTC  CROP  P03 P03_c02.jpg scan_box=769,435,1060,515 size=700x192
2026-12-01 15:14:32 UTC  CROP  P03 P03_c03.jpg scan_box=1151,434,1473,519 size=700x185
2026-12-01 15:14:32 UTC  CROP  P12 P12_c06.jpg scan_box=250,1810,714,1909 size=700x149
2026-12-01 15:14:32 UTC  CROP  P12 P12_c07.jpg scan_box=1325,1799,1586,1891 size=700x247
2026-12-01 15:14:32 UTC  CROP  P13 P13_c03.jpg scan_box=1186,2091,1275,2168 size=700x606
2026-12-01 15:14:32 UTC  CROP  P05 P05_c02.jpg scan_box=413,678,491,751 size=700x655
2026-12-01 15:15:19 UTC  APPLY  places=10 changed=2 page_sha256=b44c047e2687486450aedb6e23f72b256aaf924e8fec5211d94295102bddfc97 answers_sha256=bb98a2a847ad2ae6e23bb5d551d7031fdd0c2fc9a3baee9270caaada83fe81df unknown_commands=0
2026-12-01 15:15:21 UTC  DONE  all conditions hold
2026-12-01 15:43:50 UTC  DONE  all conditions hold
```
