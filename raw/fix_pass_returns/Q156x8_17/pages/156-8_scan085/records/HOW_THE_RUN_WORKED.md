# How the run worked: Q156x8_17_156-8_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_17_156-8_085

Page: cote 156-8, scan 85. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:34:51 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=30
2026-12-03 13:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=309,138,421,200 size=700x388
2026-12-03 13:36:08 UTC  CROP  P02 P02_c01.jpg scan_box=447,99,549,195 size=700x659
2026-12-03 13:36:08 UTC  CROP  P03 P03_c01.jpg scan_box=713,217,1032,287 size=700x154
2026-12-03 13:36:08 UTC  CROP  P04 P04_c01.jpg scan_box=1055,214,1316,317 size=700x276
2026-12-03 13:36:09 UTC  CROP  P05 P05_c01.jpg scan_box=1288,193,1333,235 size=700x653
2026-12-03 13:36:09 UTC  CROP  P09 P09_c01.jpg scan_box=651,630,829,711 size=700x319
2026-12-03 13:36:09 UTC  CROP  P09 P09_c02.jpg scan_box=1279,629,1595,711 size=700x182
2026-12-03 13:36:09 UTC  CROP  P10 P10_c01.jpg scan_box=578,825,725,925 size=700x476
2026-12-03 13:36:09 UTC  CROP  P10 P10_c02.jpg scan_box=809,823,1046,889 size=700x195
2026-12-03 13:36:09 UTC  CROP  P11 P11_c01.jpg scan_box=1132,872,1511,1004 size=700x244
2026-12-03 13:36:10 UTC  CROP  P13 P13_c01.jpg scan_box=479,1108,780,1201 size=700x216
2026-12-03 13:36:10 UTC  CROP  P14 P14_c01.jpg scan_box=1205,1159,1480,1250 size=700x232
2026-12-03 13:36:10 UTC  CROP  P16 P16_c01.jpg scan_box=838,1340,924,1440 size=602x700
2026-12-03 13:36:10 UTC  CROP  P17 P17_c01.jpg scan_box=1067,1350,1263,1420 size=700x250
2026-12-03 13:36:10 UTC  CROP  P20 P20_c01.jpg scan_box=1337,1430,1479,1517 size=700x429
2026-12-03 13:36:10 UTC  CROP  P22 P22_c01.jpg scan_box=985,1521,1231,1605 size=700x239
2026-12-03 13:36:11 UTC  CROP  P25 P25_c01.jpg scan_box=601,1734,688,1803 size=700x555
2026-12-03 13:36:11 UTC  CROP  P26 P26_c01.jpg scan_box=977,1652,1580,1752 size=700x116
2026-12-03 13:36:11 UTC  CROP  P27 P27_c01.jpg scan_box=817,1865,963,1958 size=700x446
2026-12-03 13:36:11 UTC  CROP  P27 P27_c02.jpg scan_box=975,1845,1297,1935 size=700x196
2026-12-03 13:36:11 UTC  CROP  P28 P28_c01.jpg scan_box=315,2074,714,2148 size=700x130
2026-12-03 13:36:11 UTC  CROP  P29 P29_c01.jpg scan_box=1269,2093,1347,2176 size=658x700
2026-12-03 13:36:11 UTC  CROP  P31 P31_c01.jpg scan_box=0,374,231,825 size=359x700 on=page.jpg
2026-12-03 13:36:12 UTC  CROP  P31 P31_c02.jpg scan_box=15,67,407,526 size=598x700 on=page.jpg
2026-12-03 13:36:12 UTC  CROP  P31 P31_c03.jpg scan_box=211,27,499,327 size=672x700 on=page.jpg
2026-12-03 13:38:00 UTC  CROP  P31 P31_c04.jpg scan_box=7,27,499,809 size=440x700 on=page.jpg
2026-12-03 13:38:48 UTC  READINGS  places=25 letters=46 seen_sha256=0dadd5cc284957d9095f0b3ae06914b8f207f429a23f31c269279e9e6c9e9f64
2026-12-03 13:41:43 UTC  APPLY  places=25 changed=11 page_sha256=397d12950cd3977a9a1b650c6bddafce4535295f51a085dbe75881248c9cad23 answers_sha256=17dc31675438ab26c5489312d8de88485056d5287b56692fa4c85d016624daba unknown_commands=0
2026-12-03 13:41:43 UTC  DONE  all conditions hold
2026-12-03 14:11:54 UTC  APPLY  places=25 changed=12 page_sha256=fb93db2477a7c76472046a20be6bc3ecbb68d4ed46962437ecb58b283777f8cd answers_sha256=e8bce986e52e94c60f683a381018f4b5160f3a3590f6725eb0e1ed5fcd08dc4a unknown_commands=0
2026-12-03 14:11:54 UTC  DONE  all conditions hold
2026-12-03 14:13:32 UTC  CROP  P09 P09_c03.jpg scan_box=1213,634,1285,727 size=542x700
2026-12-03 14:13:53 UTC  APPLY  places=25 changed=12 page_sha256=fb93db2477a7c76472046a20be6bc3ecbb68d4ed46962437ecb58b283777f8cd answers_sha256=a58cb1f940051a26920eeb4a09fb982e536e1a41489e7db570f8e23e09e1a4b2 unknown_commands=0
2026-12-03 14:13:53 UTC  DONE  all conditions hold
2026-12-03 14:19:51 UTC  DONE  all conditions hold
```
