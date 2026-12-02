# How the run worked: Q8_89_8_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_89_8_081

Page: cote 8, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| PLAIN | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:09 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=19
2026-12-02 12:43:42 UTC  CROP  P01 P01_c01.jpg scan_box=459,87,566,160 size=700x478
2026-12-02 12:43:42 UTC  CROP  P01 P01_c02.jpg scan_box=799,85,997,162 size=700x272
2026-12-02 12:43:42 UTC  CROP  P01 P01_c03.jpg scan_box=1186,92,1332,181 size=700x427
2026-12-02 12:43:42 UTC  CROP  P01 P01_c04.jpg scan_box=1328,82,1462,162 size=700x418
2026-12-02 12:43:42 UTC  CROP  P03 P03_c01.jpg scan_box=994,300,1081,397 size=628x700
2026-12-02 12:43:42 UTC  CROP  P04 P04_c01.jpg scan_box=613,475,690,588 size=477x700
2026-12-02 12:43:43 UTC  CROP  P05 P05_c01.jpg scan_box=739,622,829,712 size=700x700
2026-12-02 12:43:43 UTC  CROP  P08 P08_c01.jpg scan_box=394,921,512,990 size=700x409
2026-12-02 12:43:43 UTC  CROP  P10 P10_c01.jpg scan_box=1359,1087,1526,1194 size=700x449
2026-12-02 12:43:43 UTC  CROP  P11 P11_c01.jpg scan_box=284,1170,707,1287 size=700x194
2026-12-02 12:43:43 UTC  CROP  P14 P14_c01.jpg scan_box=1519,1285,1622,1359 size=700x503
2026-12-02 12:43:44 UTC  CROP  P15 P15_c01.jpg scan_box=1101,1385,1345,1489 size=700x298
2026-12-02 12:43:44 UTC  CROP  P17 P17_c01.jpg scan_box=606,1648,796,1749 size=700x372
2026-12-02 12:43:44 UTC  CROP  P18 P18_c01.jpg scan_box=466,1871,629,1929 size=700x249
2026-12-02 12:43:44 UTC  CROP  P19 P19_c01.jpg scan_box=641,1841,896,1937 size=700x264
2026-12-02 12:46:48 UTC  READINGS  places=12 letters=20 seen_sha256=bc4106456e23a2bfa61c474f04995d7629f87042ba6913116a3b14b770c8ef77
2026-12-02 12:50:15 UTC  CROP  P01 P01_c05.jpg scan_box=1374,87,1441,149 size=700x648
2026-12-02 12:50:15 UTC  CROP  P07 P07_c01.jpg scan_box=1219,780,1289,854 size=662x700
2026-12-02 12:50:15 UTC  CROP  X01 X01_c01.jpg scan_box=949,190,1105,282 size=700x413 on=G01
2026-12-02 12:58:24 UTC  APPLY  places=12 changed=7 page_sha256=1516fc10120a892ce4fdc80dd4ba2ed66f64e532db0a5bfbd7309cc5a11489a8 answers_sha256=3140266df9fe78117a1cff65f0ff6df7ca66597383a198940ca04ad2eeff6e79 unknown_commands=0
2026-12-02 12:58:25 UTC  DONE  all conditions hold
2026-12-02 12:59:47 UTC  DONE  all conditions hold
```
