# How the run worked: Q134x2_10_134-2_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_10_134-2_069

Page: cote 134-2, scan 69. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:04 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=30
2026-12-02 12:59:38 UTC  CROP  P01 P01_c01.jpg scan_box=1089,242,1169,299 size=700x499
2026-12-02 12:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=1238,278,1342,367 size=700x599
2026-12-02 12:59:38 UTC  CROP  P04 P04_c01.jpg scan_box=878,571,972,625 size=700x402
2026-12-02 12:59:39 UTC  CROP  P05 P05_c01.jpg scan_box=972,572,1046,626 size=700x511
2026-12-02 12:59:39 UTC  CROP  P09 P09_c01.jpg scan_box=473,841,876,894 size=700x92
2026-12-02 12:59:39 UTC  CROP  P10 P10_c01.jpg scan_box=822,837,971,897 size=700x282
2026-12-02 12:59:40 UTC  CROP  P13 P13_c01.jpg scan_box=699,1405,889,1493 size=700x324
2026-12-02 12:59:40 UTC  CROP  P22 P22_c01.jpg scan_box=884,1846,954,1907 size=700x610
2026-12-02 12:59:40 UTC  CROP  P24 P24_c01.jpg scan_box=372,1894,491,1961 size=700x394
2026-12-02 12:59:41 UTC  CROP  P28 P28_c01.jpg scan_box=1316,1978,1377,2040 size=689x700
2026-12-02 12:59:41 UTC  CROP  P28 P28_c02.jpg scan_box=412,2019,545,2106 size=700x458
2026-12-02 13:00:51 UTC  READINGS  places=10 letters=19 seen_sha256=774f31b60b843f8d548fc4644eb4ca1b7cbb152cb2d0f9ac1288f3ed0312ba81
2026-12-02 13:02:08 UTC  CROP  P24 P24_c02.jpg scan_box=249,1920,588,1975 size=700x114
2026-12-02 13:03:43 UTC  APPLY  places=10 changed=4 page_sha256=0d123de022c7c6c933523abe0ef27929395650c9a5e83538bdbc502dbd9665ad answers_sha256=c253a6356524c7f8a39178ef06846db99e91d7e2890587a3f0d9aa54f9ace964 unknown_commands=0
2026-12-02 13:03:43 UTC  DONE  all conditions hold
2026-12-02 13:23:56 UTC  DONE  all conditions hold
```
