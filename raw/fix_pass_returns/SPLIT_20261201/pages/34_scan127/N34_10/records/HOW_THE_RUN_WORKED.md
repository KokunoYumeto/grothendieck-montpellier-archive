# How the run worked: N34_10_34_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_10_34_127

Page: cote 34, scan 127. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:03 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=10
2026-12-01 17:49:30 UTC  CROP  P04 P04_c01.jpg scan_box=656,137,733,209 size=700x655
2026-12-01 17:49:31 UTC  CROP  P13 P13_c01.jpg scan_box=745,533,870,624 size=700x510
2026-12-01 17:49:31 UTC  CROP  P21 P21_c01.jpg scan_box=782,1069,1061,1160 size=700x228
2026-12-01 17:49:32 UTC  CROP  P23 P23_c01.jpg scan_box=619,1138,886,1235 size=700x254
2026-12-01 17:49:33 UTC  CROP  P25 P25_c01.jpg scan_box=1273,1244,1367,1309 size=700x484
2026-12-01 17:49:34 UTC  CROP  P27 P27_c01.jpg scan_box=308,1453,464,1539 size=700x386
2026-12-01 17:49:35 UTC  CROP  P34 P34_c01.jpg scan_box=815,1964,943,2037 size=700x399
2026-12-01 17:49:35 UTC  CROP  P34 P34_c02.jpg scan_box=925,1949,1079,2037 size=700x400
2026-12-01 17:49:36 UTC  CROP  P34 P34_c03.jpg scan_box=1081,1954,1283,2049 size=700x329
2026-12-01 17:49:36 UTC  CROP  P34 P34_c04.jpg scan_box=1274,1948,1432,2047 size=700x439
2026-12-01 17:49:54 UTC  READINGS  places=7 letters=14 seen_sha256=2910a2e6c24cf82dda465d5d100630b1494ecc1f6d8c52b70eff229ae274fd03
2026-12-01 17:51:06 UTC  APPLY  places=7 changed=3 page_sha256=1d340492a260087f59b1a7993897d0edd39e7eed66d00df72e82cd9453be7514 answers_sha256=6f8f0c408826c18afffe30c91821e8c16ba6b10d47b1f4b95bcebf421a07b791 unknown_commands=0
2026-12-01 17:51:06 UTC  DONE  all conditions hold
2026-12-01 18:06:00 UTC  DONE  all conditions hold
```
