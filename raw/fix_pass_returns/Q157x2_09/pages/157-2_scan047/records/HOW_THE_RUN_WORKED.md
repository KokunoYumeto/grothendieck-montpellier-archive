# How the run worked: Q157x2_09_157-2_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_09_157-2_047

Page: cote 157-2, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:18 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 15:48:45 UTC  CROP  P01 P01_c01.jpg scan_box=657,108,818,207 size=700x430
2026-12-03 15:48:45 UTC  CROP  P01 P01_c02.jpg scan_box=1046,110,1454,220 size=700x189
2026-12-03 15:48:46 UTC  CROP  P02 P02_c01.jpg scan_box=234,200,634,290 size=700x158
2026-12-03 15:48:46 UTC  CROP  P03 P03_c01.jpg scan_box=687,276,932,404 size=700x366
2026-12-03 15:48:46 UTC  CROP  P03 P03_c02.jpg scan_box=892,385,1318,499 size=700x187
2026-12-03 15:48:46 UTC  CROP  P05 P05_c01.jpg scan_box=975,823,1186,887 size=700x212
2026-12-03 15:48:46 UTC  CROP  P06 P06_c01.jpg scan_box=256,945,397,1021 size=700x377
2026-12-03 15:48:47 UTC  CROP  P07 P07_c01.jpg scan_box=493,1222,687,1333 size=700x401
2026-12-03 15:48:47 UTC  CROP  P07 P07_c02.jpg scan_box=770,1234,916,1321 size=700x417
2026-12-03 15:48:47 UTC  CROP  P08 P08_c01.jpg scan_box=517,1672,847,1795 size=700x261
2026-12-03 15:48:47 UTC  CROP  P08 P08_c02.jpg scan_box=413,1603,700,1763 size=700x390
2026-12-03 15:48:47 UTC  CROP  P08 P08_c03.jpg scan_box=839,1476,1242,1604 size=700x222
2026-12-03 15:48:48 UTC  CROP  P09 P09_c01.jpg scan_box=265,1836,390,1918 size=700x459
2026-12-03 15:48:48 UTC  CROP  P14 P14_c01.jpg scan_box=267,2270,426,2343 size=700x321
2026-12-03 15:48:48 UTC  CROP  P16 P16_c01.jpg scan_box=987,2266,1096,2326 size=700x385
2026-12-03 15:48:48 UTC  CROP  P17 P17_c01.jpg scan_box=1442,2255,1664,2340 size=700x268
2026-12-03 15:51:05 UTC  READINGS  places=11 letters=11 seen_sha256=66b2151354f997200922517a34e4830f2972f8ce645d76439b0e958fcc474fb0
2026-12-03 15:54:05 UTC  CROP  X01 X01_c01.jpg scan_box=898,2270,987,2325 size=700x433 on=G05
2026-12-03 15:55:44 UTC  APPLY  places=11 changed=9 page_sha256=d02a10fbf026414ecb0add38776ef765fa6ae9c52c1436574778f1d2b5bfdb37 answers_sha256=bb5135258ab39d81a893c809d48bc2d7d869762fea24b95caeea932920a9b41b unknown_commands=0
2026-12-03 15:55:44 UTC  DONE  all conditions hold
2026-12-03 15:56:28 UTC  DONE  all conditions hold
```
