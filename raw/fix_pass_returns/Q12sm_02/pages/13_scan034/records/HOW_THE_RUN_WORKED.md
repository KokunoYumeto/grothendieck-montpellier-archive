# How the run worked: Q12sm_02_13_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12sm_02_13_034

Page: cote 13, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:20 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=32
2026-12-02 15:48:15 UTC  CROP  P01 P01_c01.jpg scan_box=909,60,1081,202 size=700x578
2026-12-02 15:48:16 UTC  CROP  P02 P02_c01.jpg scan_box=327,313,651,404 size=700x197
2026-12-02 15:48:16 UTC  CROP  P05 P05_c01.jpg scan_box=1129,726,1284,818 size=700x415
2026-12-02 15:48:16 UTC  CROP  P07 P07_c01.jpg scan_box=1421,783,1566,864 size=700x391
2026-12-02 15:48:16 UTC  CROP  X01 X01_c01.jpg scan_box=888,1341,1036,1431 size=700x426 on=G04
2026-12-02 15:48:16 UTC  CROP  X01 X01_c02.jpg scan_box=1157,1322,1316,1418 size=700x423 on=G04
2026-12-02 15:48:16 UTC  CROP  P14 P14_c01.jpg scan_box=253,1447,775,1540 size=700x125
2026-12-02 15:48:16 UTC  CROP  P15 P15_c01.jpg scan_box=459,1519,546,1588 size=700x555
2026-12-02 15:48:17 UTC  CROP  P17 P17_c01.jpg scan_box=814,1527,1109,1616 size=700x211
2026-12-02 15:48:17 UTC  CROP  P19 P19_c01.jpg scan_box=872,1614,1435,1751 size=700x170
2026-12-02 15:48:17 UTC  CROP  P22 P22_c01.jpg scan_box=1023,1662,1619,1763 size=700x119
2026-12-02 15:48:17 UTC  CROP  P23 P23_c01.jpg scan_box=497,1813,702,1900 size=700x297
2026-12-02 15:48:17 UTC  CROP  P24 P24_c01.jpg scan_box=894,1773,1093,1859 size=700x303 on=G05
2026-12-02 15:48:17 UTC  CROP  P26 P26_c01.jpg scan_box=587,1878,706,1960 size=700x482
2026-12-02 15:48:18 UTC  CROP  P27 P27_c01.jpg scan_box=274,1966,588,2071 size=700x234
2026-12-02 15:48:18 UTC  CROP  P30 P30_c01.jpg scan_box=781,2057,1007,2146 size=700x276
2026-12-02 15:48:18 UTC  CROP  P31 P31_c01.jpg scan_box=30,0,198,224 size=525x700 on=page.jpg
2026-12-02 15:48:18 UTC  CROP  P32 P32_c01.jpg scan_box=15,2025,276,2149 size=700x333
2026-12-02 15:48:58 UTC  CROP  P22 P22_c02.jpg scan_box=695,1672,1081,1794 size=700x221
2026-12-02 15:49:39 UTC  READINGS  places=16 letters=18 seen_sha256=05ec7ba19fa6e55c4e204e4794640e4b728ec8947ab623b833a84337a5a4c83d
2026-12-02 15:51:24 UTC  CROP  P17 P17_c02.jpg scan_box=836,1582,1008,1688 size=700x431
2026-12-02 15:53:26 UTC  APPLY  places=16 changed=7 page_sha256=795ca28853fd363977ebcbc298c78427e25bc575c75f69279f96c05eff676603 answers_sha256=b0a371906d43adcadfde93b9d14ae8466987c6f0460bcb72daf8ac8f1670d525 unknown_commands=0
2026-12-02 15:53:26 UTC  DONE  all conditions hold
```
