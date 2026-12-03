# How the run worked: Q157x5_86_157-5_432

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_86_157-5_432

Page: cote 157-5, scan 432. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 14 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:23 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=27
2026-12-03 15:29:13 UTC  CROP  P01 P01_c01.jpg scan_box=858,55,1008,132 size=700x359
2026-12-03 15:29:13 UTC  CROP  P02 P02_c01.jpg scan_box=490,204,585,288 size=700x619
2026-12-03 15:29:13 UTC  CROP  P03 P03_c01.jpg scan_box=235,405,458,488 size=700x261
2026-12-03 15:29:13 UTC  CROP  P06 P06_c01.jpg scan_box=1438,523,1558,598 size=700x438
2026-12-03 15:29:14 UTC  CROP  P13 P13_c01.jpg scan_box=1137,845,1402,972 size=700x335
2026-12-03 15:29:14 UTC  CROP  P15 P15_c01.jpg scan_box=1289,1064,1426,1153 size=700x455
2026-12-03 15:29:15 UTC  CROP  P16 P16_c01.jpg scan_box=737,1139,1163,1246 size=700x176
2026-12-03 15:29:15 UTC  CROP  P17 P17_c01.jpg scan_box=497,1331,902,1420 size=700x154
2026-12-03 15:29:15 UTC  CROP  P20 P20_c01.jpg scan_box=1402,1456,1566,1568 size=700x478
2026-12-03 15:29:16 UTC  CROP  P23 P23_c01.jpg scan_box=693,1792,919,1892 size=700x310
2026-12-03 15:29:16 UTC  CROP  P24 P24_c01.jpg scan_box=933,1837,1025,1937 size=644x700
2026-12-03 15:29:16 UTC  CROP  P25 P25_c01.jpg scan_box=1205,1833,1384,1914 size=700x317
2026-12-03 15:29:16 UTC  CROP  P26 P26_c01.jpg scan_box=1056,1920,1200,2031 size=700x540
2026-12-03 15:29:17 UTC  CROP  P27 P27_c01.jpg scan_box=1100,1973,1618,2099 size=700x170
2026-12-03 15:29:17 UTC  CROP  P28 P28_c01.jpg scan_box=23,498,307,631 size=700x328 on=G02
2026-12-03 15:29:17 UTC  CROP  P29 P29_c01.jpg scan_box=12,518,554,1115 size=636x700 on=G02
2026-12-03 15:30:24 UTC  CROP  P29 P29_c02.jpg scan_box=6,850,444,1410 size=548x700 on=G03
2026-12-03 15:31:07 UTC  READINGS  places=16 letters=16 seen_sha256=a70ae0100fa128c49a8855499aeb3899e000ece139faaa4a57330bd4e7219727
2026-12-03 15:32:48 UTC  CROP  P29 P29_c03.jpg scan_box=183,608,585,1101 size=571x700 on=G03
2026-12-03 15:34:58 UTC  APPLY  places=16 changed=15 page_sha256=2d6b800b5e517f604ce9a8f0afff7801989d2bd583aba487496016e8635791ce answers_sha256=c37d5733a84cac9779d4cdd5b015eb059f2e8b0abeb4996897b70538576c0fbb unknown_commands=0
2026-12-03 15:34:58 UTC  DONE  all conditions hold
```
