# How the run worked: Q157x2_69_157-2_344

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_69_157-2_344

Page: cote 157-2, scan 344. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:23 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=35
2026-12-03 15:30:33 UTC  CROP  P06 P06_c01.jpg scan_box=1005,580,1305,683 size=700x240
2026-12-03 15:30:33 UTC  CROP  P13 P13_c01.jpg scan_box=1228,917,1429,1001 size=700x293
2026-12-03 15:30:33 UTC  CROP  P15 P15_c01.jpg scan_box=329,1101,529,1199 size=700x343
2026-12-03 15:30:33 UTC  CROP  P16 P16_c01.jpg scan_box=763,1088,915,1185 size=700x447
2026-12-03 15:30:34 UTC  CROP  P17 P17_c01.jpg scan_box=217,1198,356,1275 size=700x388
2026-12-03 15:30:34 UTC  CROP  P19 P19_c01.jpg scan_box=435,1586,528,1673 size=700x655
2026-12-03 15:30:34 UTC  CROP  P21 P21_c01.jpg scan_box=688,1716,933,1787 size=700x203
2026-12-03 15:30:35 UTC  CROP  P23 P23_c01.jpg scan_box=644,1782,797,1862 size=700x366
2026-12-03 15:30:35 UTC  CROP  P24 P24_c01.jpg scan_box=935,1764,1053,1847 size=700x492
2026-12-03 15:30:35 UTC  CROP  P26 P26_c01.jpg scan_box=1453,1779,1587,1873 size=700x491
2026-12-03 15:30:35 UTC  CROP  P28 P28_c01.jpg scan_box=1201,1863,1370,1929 size=700x273
2026-12-03 15:30:36 UTC  CROP  P30 P30_c01.jpg scan_box=703,2010,817,2090 size=700x491
2026-12-03 15:30:36 UTC  CROP  P36 P36_c01.jpg scan_box=1318,1981,1670,2225 size=700x485
2026-12-03 15:32:49 UTC  READINGS  places=13 letters=13 seen_sha256=9c8fe95050a45811dcf33b117adf4b0f9c2b67a71820bac662eac1d45394aabe
2026-12-03 15:35:01 UTC  CROP  P36 P36_c02.jpg scan_box=1616,2136,1675,2215 size=523x700 on=G05
2026-12-03 15:35:02 UTC  CROP  P26 P26_c02.jpg scan_box=1292,1708,1428,1797 size=700x458 on=G04
2026-12-03 15:35:53 UTC  CROP  X01 X01_c01.jpg scan_box=1273,1567,1615,1672 size=700x215 on=G04
2026-12-03 15:37:17 UTC  APPLY  places=13 changed=11 page_sha256=c4d95326415e488541af16d36913a40d222d90a46bf1dda9ed7c96875ec3e0e9 answers_sha256=010c068939e907ba9bd054540b6a0f4f3d10722d2b3a7dd981683d7fc39dbf15 unknown_commands=0
2026-12-03 15:37:17 UTC  DONE  all conditions hold
2026-12-03 15:59:44 UTC  DONE  all conditions hold
```
