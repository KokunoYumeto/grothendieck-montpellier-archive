# How the run worked: Q156x9_13_156-9_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_13_156-9_064

Page: cote 156-9, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:49:14 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=16
2026-12-03 14:50:02 UTC  CROP  P01 P01_c01.jpg scan_box=610,74,941,163 size=700x188
2026-12-03 14:50:03 UTC  CROP  P01 P01_c02.jpg scan_box=1169,72,1392,157 size=700x267
2026-12-03 14:50:03 UTC  CROP  P02 P02_c01.jpg scan_box=452,242,725,336 size=700x241
2026-12-03 14:50:03 UTC  CROP  P02 P02_c02.jpg scan_box=933,247,1279,338 size=700x184
2026-12-03 14:50:03 UTC  CROP  P03 P03_c01.jpg scan_box=680,551,944,646 size=700x252
2026-12-03 14:50:04 UTC  CROP  P04 P04_c01.jpg scan_box=1070,564,1286,634 size=700x227
2026-12-03 14:50:04 UTC  CROP  P05 P05_c01.jpg scan_box=532,658,786,735 size=700x212
2026-12-03 14:50:04 UTC  CROP  P05 P05_c02.jpg scan_box=976,768,1232,863 size=700x260
2026-12-03 14:50:05 UTC  CROP  P05 P05_c03.jpg scan_box=1148,871,1358,999 size=700x427
2026-12-03 14:50:05 UTC  CROP  P06 P06_c01.jpg scan_box=544,1189,769,1263 size=700x230
2026-12-03 14:50:05 UTC  CROP  P06 P06_c02.jpg scan_box=858,1184,1086,1260 size=700x233
2026-12-03 14:50:05 UTC  CROP  P08 P08_c01.jpg scan_box=1080,1305,1170,1389 size=700x653
2026-12-03 14:50:05 UTC  CROP  P10 P10_c01.jpg scan_box=905,1438,1050,1511 size=700x352
2026-12-03 14:50:06 UTC  CROP  P11 P11_c01.jpg scan_box=893,1686,1042,1756 size=700x329
2026-12-03 14:50:06 UTC  CROP  P11 P11_c02.jpg scan_box=1288,1679,1490,1765 size=700x298
2026-12-03 14:50:06 UTC  CROP  P12 P12_c01.jpg scan_box=451,1929,802,2049 size=700x239
2026-12-03 14:50:06 UTC  CROP  P12 P12_c02.jpg scan_box=1376,1912,1665,2022 size=700x266
2026-12-03 14:50:07 UTC  CROP  P13 P13_c01.jpg scan_box=1029,2081,1259,2185 size=700x317
2026-12-03 14:50:07 UTC  CROP  P14 P14_c01.jpg scan_box=641,2220,789,2298 size=700x369
2026-12-03 14:50:07 UTC  CROP  P14 P14_c02.jpg scan_box=802,2217,1081,2326 size=700x273
2026-12-03 14:50:07 UTC  CROP  P15 P15_c01.jpg scan_box=246,2288,319,2340 size=700x499
2026-12-03 14:50:08 UTC  CROP  P16 P16_c01.jpg scan_box=1121,2271,1237,2345 size=700x447
2026-12-03 14:51:14 UTC  READINGS  places=14 letters=27 seen_sha256=91e81fea6e6ae151cda1560fb15b600834199ac8a3f0a82b5ccd14ca40e877ea
2026-12-03 14:52:25 UTC  APPLY  places=14 changed=13 page_sha256=21ab740485e191d56d6e515000961b30faf9d8ff00325f20cb161318eba249a6 answers_sha256=41eec06a988c63cd44db45472850173bd91e347bb204d9edb65d8c67ca0862f4 unknown_commands=0
2026-12-03 14:52:25 UTC  DONE  all conditions hold
2026-12-03 15:09:17 UTC  DONE  all conditions hold
```
