# How the run worked: Q121_02_121_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_02_121_024

Page: cote 121, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:47 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=27
2026-12-02 09:18:57 UTC  CROP  P01 P01_c01.jpg scan_box=247,47,371,110 size=700x356
2026-12-02 09:18:58 UTC  CROP  P04 P04_c01.jpg scan_box=1173,199,1268,274 size=700x553
2026-12-02 09:18:58 UTC  CROP  P05 P05_c01.jpg scan_box=1285,298,1420,375 size=700x399
2026-12-02 09:18:58 UTC  CROP  P07 P07_c01.jpg scan_box=677,344,1108,438 size=700x153
2026-12-02 09:18:58 UTC  CROP  P07 P07_c02.jpg scan_box=1099,339,1641,461 size=700x158
2026-12-02 09:18:58 UTC  CROP  P08 P08_c01.jpg scan_box=1322,412,1441,482 size=700x412
2026-12-02 09:18:58 UTC  CROP  P09 P09_c01.jpg scan_box=271,489,365,583 size=700x700
2026-12-02 09:18:59 UTC  CROP  P10 P10_c01.jpg scan_box=354,558,480,631 size=700x406
2026-12-02 09:18:59 UTC  CROP  P11 P11_c01.jpg scan_box=1266,549,1489,624 size=700x235
2026-12-02 09:18:59 UTC  CROP  P12 P12_c01.jpg scan_box=342,735,428,814 size=700x643
2026-12-02 09:18:59 UTC  CROP  P13 P13_c01.jpg scan_box=1137,690,1222,776 size=692x700
2026-12-02 09:18:59 UTC  CROP  P15 P15_c01.jpg scan_box=277,807,423,944 size=700x657
2026-12-02 09:18:59 UTC  CROP  P16 P16_c01.jpg scan_box=839,824,933,892 size=700x506
2026-12-02 09:18:59 UTC  CROP  P20 P20_c01.jpg scan_box=1030,991,1167,1074 size=700x424
2026-12-02 09:19:00 UTC  CROP  P21 P21_c01.jpg scan_box=564,1088,659,1150 size=700x457
2026-12-02 09:19:00 UTC  CROP  P24 P24_c01.jpg scan_box=684,1206,901,1297 size=700x294
2026-12-02 09:19:00 UTC  CROP  P25 P25_c01.jpg scan_box=1013,1213,1104,1289 size=700x585
2026-12-02 09:19:00 UTC  CROP  P27 P27_c01.jpg scan_box=517,1668,777,1754 size=700x232
2026-12-02 09:20:02 UTC  READINGS  places=17 letters=31 seen_sha256=6bcfd79704484f77509eb5ca183a33b09671121198a787dfe75a8fdb21b9ddc3
2026-12-02 09:21:18 UTC  CROP  X01 X01_c01.jpg scan_box=278,399,445,480 size=700x340 on=G01
2026-12-02 09:21:49 UTC  CROP  X02 X02_c01.jpg scan_box=1368,1208,1641,1307 size=700x254 on=G03
2026-12-02 09:23:04 UTC  APPLY  places=17 changed=10 page_sha256=34e18982655cd8877df7e6d02b5917ba3bbf6a030c46f4dd174c40c9cafbac3f answers_sha256=d5f306da7053da5fb09e67a112cbfbe037443281b14b37f739ee222a20a1688d unknown_commands=0
2026-12-02 09:23:05 UTC  DONE  all conditions hold
2026-12-02 09:52:21 UTC  DONE  all conditions hold
```
