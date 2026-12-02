# How the run worked: Q142s_05_142_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_05_142_033

Page: cote 142, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:20 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-02 15:44:21 UTC  CROP  P06 P06_c01.jpg scan_box=238,312,326,399 size=700x692
2026-12-02 15:44:21 UTC  CROP  P07 P07_c01.jpg scan_box=538,323,604,386 size=700x668
2026-12-02 15:44:21 UTC  CROP  P08 P08_c01.jpg scan_box=704,311,776,385 size=681x700
2026-12-02 15:44:21 UTC  CROP  P16 P16_c01.jpg scan_box=183,537,378,696 size=700x571
2026-12-02 15:44:22 UTC  CROP  P16 P16_c02.jpg scan_box=671,507,898,671 size=700x506
2026-12-02 15:44:22 UTC  CROP  P32 P32_c01.jpg scan_box=1325,391,1653,480 size=700x190
2026-12-02 15:44:22 UTC  CROP  P33 P33_c01.jpg scan_box=1120,466,1440,536 size=700x153
2026-12-02 15:44:22 UTC  CROP  P34 P34_c01.jpg scan_box=1481,448,1609,538 size=700x492
2026-12-02 15:44:22 UTC  CROP  P35 P35_c01.jpg scan_box=1165,519,1279,609 size=700x553
2026-12-02 15:44:22 UTC  CROP  P36 P36_c01.jpg scan_box=1055,699,1285,827 size=700x390
2026-12-02 15:44:23 UTC  CROP  P36 P36_c02.jpg scan_box=1264,694,1467,801 size=700x369
2026-12-02 15:44:23 UTC  CROP  P37 P37_c01.jpg scan_box=749,856,976,926 size=700x216
2026-12-02 15:44:23 UTC  CROP  P38 P38_c01.jpg scan_box=568,1031,770,1109 size=700x270
2026-12-02 15:44:23 UTC  CROP  P38 P38_c02.jpg scan_box=1144,1014,1414,1099 size=700x220
2026-12-02 15:44:23 UTC  CROP  P38 P38_c03.jpg scan_box=1099,1116,1209,1187 size=700x452
2026-12-02 15:44:23 UTC  CROP  P39 P39_c01.jpg scan_box=441,1275,598,1365 size=700x401
2026-12-02 15:44:23 UTC  CROP  P44 P44_c01.jpg scan_box=758,1918,1025,2011 size=700x244
2026-12-02 15:44:24 UTC  CROP  P46 P46_c01.jpg scan_box=755,2133,983,2214 size=700x249
2026-12-02 15:44:24 UTC  CROP  P47 P47_c01.jpg scan_box=735,2252,1107,2336 size=700x158
2026-12-02 15:45:12 UTC  CROP  X01 X01_c01.jpg scan_box=289,386,562,583 size=700x505 on=G01
2026-12-02 15:45:58 UTC  READINGS  places=17 letters=27 seen_sha256=3a49fd54b3a3408a473d0d52bfdd7917bdee92a077f3469792df293b414875d3
2026-12-02 15:46:32 UTC  CROP  P46 P46_c02.jpg scan_box=1091,2123,1256,2215 size=700x390
2026-12-02 15:46:32 UTC  CROP  P31 P31_c01.jpg scan_box=1188,306,1481,402 size=700x229
2026-12-02 15:49:20 UTC  APPLY  places=17 changed=9 page_sha256=6793cbd82d90fbb893f99940f5929b9afc301b1d05c50675b469a29fd73301f2 answers_sha256=32690012b1abb1b1c7c4b984bbb54234ab55168b023fd1f120fd6f1fbc433878 unknown_commands=0
2026-12-02 15:49:20 UTC  DONE  all conditions hold
```
