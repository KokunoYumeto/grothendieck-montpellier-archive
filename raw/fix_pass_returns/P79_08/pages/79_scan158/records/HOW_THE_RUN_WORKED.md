# How the run worked: P79_08_79_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_08_79_158

Page: cote 79, scan 158. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:33:48 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=30
2026-12-01 18:35:02 UTC  CROP  P02 P02_c01.jpg scan_box=325,174,450,238 size=700x358
2026-12-01 18:35:03 UTC  CROP  P03 P03_c01.jpg scan_box=466,173,584,236 size=700x374
2026-12-01 18:35:03 UTC  CROP  P04 P04_c01.jpg scan_box=603,165,717,241 size=700x467
2026-12-01 18:35:04 UTC  CROP  P05 P05_c01.jpg scan_box=316,258,705,348 size=700x162
2026-12-01 18:35:04 UTC  CROP  P11 P11_c01.jpg scan_box=315,752,1230,884 size=700x101
2026-12-01 18:35:05 UTC  CROP  P12 P12_c01.jpg scan_box=465,875,765,980 size=700x245
2026-12-01 18:35:07 UTC  CROP  P12 P12_c02.jpg scan_box=998,853,1430,985 size=700x214
2026-12-01 18:35:08 UTC  CROP  P14 P14_c01.jpg scan_box=458,1026,660,1101 size=700x260
2026-12-01 18:35:09 UTC  CROP  P16 P16_c01.jpg scan_box=531,1095,1025,1220 size=700x177
2026-12-01 18:35:10 UTC  CROP  P16 P16_c02.jpg scan_box=685,1178,1356,1281 size=700x107
2026-12-01 18:35:10 UTC  CROP  P18 P18_c01.jpg scan_box=957,1413,1188,1500 size=700x264
2026-12-01 18:35:10 UTC  CROP  P19 P19_c01.jpg scan_box=288,1657,819,1767 size=700x145
2026-12-01 18:35:11 UTC  CROP  P22 P22_c01.jpg scan_box=722,1695,1059,1792 size=700x201
2026-12-01 18:35:11 UTC  CROP  P24 P24_c01.jpg scan_box=1129,1710,1237,1800 size=700x583
2026-12-01 18:35:12 UTC  CROP  P25 P25_c01.jpg scan_box=1495,1795,1670,1886 size=700x364
2026-12-01 18:35:13 UTC  CROP  P26 P26_c01.jpg scan_box=548,1950,708,2029 size=700x346
2026-12-01 18:35:14 UTC  CROP  P29 P29_c01.jpg scan_box=1499,1882,1668,1984 size=700x422
2026-12-01 18:35:14 UTC  CROP  P30 P30_c01.jpg scan_box=655,2094,857,2204 size=700x381
2026-12-01 18:35:14 UTC  CROP  P30 P30_c02.jpg scan_box=997,2148,1208,2214 size=700x219
2026-12-01 18:35:14 UTC  CROP  P31 P31_c01.jpg scan_box=20,432,692,933 size=700x522 on=page.jpg
2026-12-01 18:35:15 UTC  CROP  P31 P31_c02.jpg scan_box=16,576,600,1121 size=700x653 on=page.jpg
2026-12-01 18:35:15 UTC  CROP  P32 P32_c01.jpg scan_box=0,1093,348,1490 size=614x700 on=page.jpg
2026-12-01 18:37:14 UTC  READINGS  places=25 letters=49 seen_sha256=eb9b735a4274c24e6438b58e40ab7e07d8156f593627f0dc1ff9d9d67d30be3d
2026-12-01 18:38:20 UTC  CROP  P01 P01_c01.jpg scan_box=316,83,421,148 size=700x433
2026-12-01 18:38:21 UTC  CROP  P05 P05_c02.jpg scan_box=369,268,485,344 size=700x459
2026-12-01 18:38:22 UTC  CROP  P25 P25_c02.jpg scan_box=1568,1811,1671,1865 size=700x367
2026-12-01 18:38:23 UTC  CROP  P28 P28_c01.jpg scan_box=1149,1933,1312,2038 size=700x451 on=G05
2026-12-01 18:38:23 UTC  CROP  P16 P16_c03.jpg scan_box=957,1006,1274,1134 size=700x283
2026-12-01 18:38:24 UTC  CROP  P22 P22_c02.jpg scan_box=922,1685,1066,1762 size=700x374
2026-12-01 18:40:22 UTC  APPLY  places=25 changed=9 page_sha256=b9d928e20c4cedfc547e0a8107b3a1c653ef113d54b7022447f9ea9d78e0655a answers_sha256=4e5c900d9f53b05be9c36c34fc000e58fc2fc090ab5cfdd8a2725d0a30fe52fb unknown_commands=0
2026-12-01 18:40:22 UTC  DONE  all conditions hold
```
