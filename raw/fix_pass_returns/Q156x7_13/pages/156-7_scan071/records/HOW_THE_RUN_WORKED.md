# How the run worked: Q156x7_13_156-7_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_13_156-7_071

Page: cote 156-7, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:05 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=30
2026-12-03 11:52:54 UTC  CROP  P01 P01_c01.jpg scan_box=212,140,360,201 size=700x289
2026-12-03 11:52:55 UTC  CROP  P04 P04_c01.jpg scan_box=494,200,769,273 size=700x186
2026-12-03 11:52:55 UTC  CROP  P07 P07_c01.jpg scan_box=590,271,695,360 size=700x593
2026-12-03 11:52:55 UTC  CROP  P09 P09_c01.jpg scan_box=873,440,981,506 size=700x428
2026-12-03 11:52:55 UTC  CROP  P11 P11_c01.jpg scan_box=1364,504,1516,568 size=700x295
2026-12-03 11:52:55 UTC  CROP  P12 P12_c01.jpg scan_box=308,582,707,680 size=700x172
2026-12-03 11:52:55 UTC  CROP  P13 P13_c01.jpg scan_box=1250,677,1365,727 size=700x304
2026-12-03 11:52:56 UTC  CROP  P15 P15_c01.jpg scan_box=1120,755,1466,823 size=700x138
2026-12-03 11:52:56 UTC  CROP  P16 P16_c01.jpg scan_box=995,888,1174,965 size=700x301
2026-12-03 11:52:56 UTC  CROP  P17 P17_c01.jpg scan_box=1413,877,1622,953 size=700x255
2026-12-03 11:52:56 UTC  CROP  P19 P19_c01.jpg scan_box=330,1290,582,1385 size=700x264
2026-12-03 11:52:56 UTC  CROP  P20 P20_c01.jpg scan_box=825,1257,1035,1356 size=700x330
2026-12-03 11:52:56 UTC  CROP  P22 P22_c01.jpg scan_box=328,1462,822,1540 size=700x111
2026-12-03 11:52:56 UTC  CROP  P23 P23_c01.jpg scan_box=625,1684,1081,1769 size=700x130
2026-12-03 11:52:57 UTC  CROP  P24 P24_c01.jpg scan_box=336,1837,540,1915 size=700x268
2026-12-03 11:52:57 UTC  CROP  P26 P26_c01.jpg scan_box=851,1936,1156,2048 size=700x257
2026-12-03 11:52:57 UTC  CROP  P28 P28_c01.jpg scan_box=599,2018,857,2116 size=700x266
2026-12-03 11:52:57 UTC  CROP  P31 P31_c01.jpg scan_box=789,2175,1242,2241 size=700x102
2026-12-03 11:53:34 UTC  READINGS  places=23 letters=43 seen_sha256=1d619e018a104084048f0e1ea28525af18d3ce36867f2b726f024c1bbd0d6637
2026-12-03 11:55:18 UTC  APPLY  places=23 changed=10 page_sha256=56a58477af4c4d79a5aec68ce16b7e20efae6191df22fc643807a861251fd0e0 answers_sha256=c37a6e6f5482a0c2c00088e9d667c3c638b3932a2cac29e88abde483091bbc24 unknown_commands=0
2026-12-03 11:55:18 UTC  DONE  all conditions hold
```
