# How the run worked: Q46_05_46_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_05_46_078

Page: cote 46, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 14:47:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:17 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=43
2026-12-03 14:29:34 UTC  CROP  P01 P01_c01.jpg scan_box=1092,18,1276,93 size=700x285
2026-12-03 14:29:34 UTC  CROP  P01 P01_c02.jpg scan_box=1283,55,1398,124 size=700x420
2026-12-03 14:29:34 UTC  CROP  P03 P03_c01.jpg scan_box=1310,151,1527,224 size=700x235
2026-12-03 14:29:34 UTC  CROP  P08 P08_c01.jpg scan_box=1227,392,1292,448 size=700x603
2026-12-03 14:29:35 UTC  CROP  P09 P09_c01.jpg scan_box=1268,418,1587,488 size=700x154
2026-12-03 14:29:35 UTC  CROP  P10 P10_c01.jpg scan_box=431,539,814,624 size=700x155
2026-12-03 14:29:35 UTC  CROP  P11 P11_c01.jpg scan_box=711,672,1099,743 size=700x128
2026-12-03 14:29:35 UTC  CROP  P11 P11_c02.jpg scan_box=1331,775,1588,859 size=700x229
2026-12-03 14:29:35 UTC  CROP  P14 P14_c01.jpg scan_box=549,967,737,1029 size=700x231
2026-12-03 14:29:35 UTC  CROP  P17 P17_c01.jpg scan_box=335,1110,869,1219 size=700x143
2026-12-03 14:29:35 UTC  CROP  P17 P17_c02.jpg scan_box=1135,1096,1483,1280 size=700x370
2026-12-03 14:29:36 UTC  CROP  P18 P18_c01.jpg scan_box=364,1239,477,1316 size=700x477
2026-12-03 14:29:36 UTC  CROP  P21 P21_c01.jpg scan_box=588,1439,879,1522 size=700x200
2026-12-03 14:29:36 UTC  CROP  P24 P24_c01.jpg scan_box=874,1507,1152,1597 size=700x227
2026-12-03 14:29:36 UTC  CROP  P29 P29_c01.jpg scan_box=642,1864,901,1925 size=700x165
2026-12-03 14:29:36 UTC  CROP  P30 P30_c01.jpg scan_box=930,1846,1137,1910 size=700x216
2026-12-03 14:29:36 UTC  CROP  P31 P31_c01.jpg scan_box=1156,1823,1241,1908 size=700x700
2026-12-03 14:29:37 UTC  CROP  P34 P34_c01.jpg scan_box=1206,1886,1449,1966 size=700x230
2026-12-03 14:29:37 UTC  CROP  P35 P35_c01.jpg scan_box=1436,1888,1499,1948 size=700x667
2026-12-03 14:29:37 UTC  CROP  P37 P37_c01.jpg scan_box=1084,1966,1220,2024 size=700x299
2026-12-03 14:29:37 UTC  CROP  P39 P39_c01.jpg scan_box=324,2040,525,2096 size=700x195
2026-12-03 14:29:37 UTC  CROP  P41 P41_c01.jpg scan_box=1109,2032,1234,2093 size=700x342
2026-12-03 14:29:37 UTC  CROP  P42 P42_c01.jpg scan_box=1242,2017,1445,2089 size=700x248
2026-12-03 14:31:47 UTC  READINGS  places=20 letters=40 seen_sha256=f8ef5bfce881d573032db624c31adff9bbbdc5c723d592fa261dbb40e7700cda
2026-12-03 14:32:55 UTC  CROP  P10 P10_c02.jpg scan_box=1044,536,1132,602 size=700x525
2026-12-03 14:32:55 UTC  CROP  P11 P11_c03.jpg scan_box=957,778,1148,860 size=700x301
2026-12-03 14:34:56 UTC  CROP  X01 X01_c01.jpg scan_box=1311,1906,1446,1962 size=700x290 on=G05
2026-12-03 14:36:39 UTC  APPLY  places=20 changed=15 page_sha256=d2a6d85b9502ad1cf70b90f04f501a247459785f1a686ef2a41fbc7c87579da3 answers_sha256=3352e3e8320c9861a8b20dfd624c1cdd8cfad096ef7ef7d2cea08f4880224777 unknown_commands=0
2026-12-03 14:36:39 UTC  DONE  all conditions hold
2026-12-03 14:47:54 UTC  DONE  all conditions hold
```
