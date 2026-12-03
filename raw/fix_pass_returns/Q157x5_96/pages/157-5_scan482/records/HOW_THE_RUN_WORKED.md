# How the run worked: Q157x5_96_157-5_482

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_96_157-5_482

Page: cote 157-5, scan 482. Written by tools/done.py from out/progress.log, 2026-12-03 17:11:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:07:07 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-03 17:08:09 UTC  CROP  P01 P01_c01.jpg scan_box=922,25,1086,120 size=700x405
2026-12-03 17:08:10 UTC  CROP  P01 P01_c02.jpg scan_box=659,121,754,205 size=700x619
2026-12-03 17:08:10 UTC  CROP  P02 P02_c01.jpg scan_box=1083,403,1260,512 size=700x431
2026-12-03 17:08:11 UTC  CROP  P04 P04_c01.jpg scan_box=1524,398,1666,500 size=700x503
2026-12-03 17:08:11 UTC  CROP  P05 P05_c01.jpg scan_box=506,555,613,653 size=700x641
2026-12-03 17:08:12 UTC  CROP  P08 P08_c01.jpg scan_box=229,643,583,764 size=700x239
2026-12-03 17:08:13 UTC  CROP  P09 P09_c01.jpg scan_box=1165,583,1312,698 size=700x548
2026-12-03 17:08:13 UTC  CROP  P10 P10_c01.jpg scan_box=716,731,1087,858 size=700x240
2026-12-03 17:08:14 UTC  CROP  P15 P15_c01.jpg scan_box=1061,1365,1245,1460 size=700x361
2026-12-03 17:08:14 UTC  CROP  P15 P15_c02.jpg scan_box=1231,1248,1363,1392 size=642x700
2026-12-03 17:08:15 UTC  CROP  P15 P15_c03.jpg scan_box=1363,1209,1675,1377 size=700x377 on=page.jpg
2026-12-03 17:08:15 UTC  CROP  P16 P16_c01.jpg scan_box=465,1992,628,2121 size=700x554
2026-12-03 17:08:16 UTC  CROP  P16 P16_c02.jpg scan_box=1244,1953,1588,2068 size=700x234
2026-12-03 17:08:16 UTC  CROP  P17 P17_c01.jpg scan_box=940,2097,1079,2199 size=700x514
2026-12-03 17:08:17 UTC  CROP  P17 P17_c02.jpg scan_box=1088,2138,1190,2237 size=700x679
2026-12-03 17:09:09 UTC  READINGS  places=10 letters=10 seen_sha256=641901a784642f881f7525825f14da65a551fd9644d965318b5ecbb284f1e24f
2026-12-03 17:10:25 UTC  CROP  X01 X01_c01.jpg scan_box=1283,1438,1524,1549 size=700x322 on=G03
2026-12-03 17:11:46 UTC  APPLY  places=10 changed=10 page_sha256=2d5b03136d6005e5e3eb5565dae0049ee1d1c59f4d76865120e69a72d1aff0d5 answers_sha256=e4175cebbbd18eb314ffc0a2613e998e9b3d2d034c93c3a2b5cd5b596deb8afb unknown_commands=0
2026-12-03 17:11:46 UTC  DONE  all conditions hold
```
