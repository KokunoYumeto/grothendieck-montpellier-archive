# How the run worked: Q121_05_121_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_05_121_042

Page: cote 121, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:38:17 UTC  PLACES  places=19 pictures=1 his=0 placed_by_map=1
2026-12-02 08:39:34 UTC  CROP  P01 P01_c01.jpg scan_box=337,118,419,178 size=700x512
2026-12-02 08:39:34 UTC  CROP  P02 P02_c01.jpg scan_box=195,262,251,314 size=700x650
2026-12-02 08:39:34 UTC  CROP  P03 P03_c01.jpg scan_box=463,264,522,316 size=700x617
2026-12-02 08:39:34 UTC  CROP  P04 P04_c01.jpg scan_box=290,309,431,369 size=700x298
2026-12-02 08:39:34 UTC  CROP  P06 P06_c01.jpg scan_box=227,435,291,481 size=700x503
2026-12-02 08:39:35 UTC  CROP  P07 P07_c01.jpg scan_box=317,418,366,471 size=647x700
2026-12-02 08:39:35 UTC  CROP  P08 P08_c01.jpg scan_box=378,405,429,448 size=700x590
2026-12-02 08:39:35 UTC  CROP  P09 P09_c01.jpg scan_box=426,423,478,466 size=700x579
2026-12-02 08:39:35 UTC  CROP  P10 P10_c01.jpg scan_box=559,432,617,478 size=700x555
2026-12-02 08:39:35 UTC  CROP  P11 P11_c01.jpg scan_box=211,479,255,519 size=700x636
2026-12-02 08:39:35 UTC  CROP  P12 P12_c01.jpg scan_box=376,463,413,504 size=632x700
2026-12-02 08:39:36 UTC  CROP  P13 P13_c01.jpg scan_box=492,470,539,514 size=700x655
2026-12-02 08:39:36 UTC  CROP  P14 P14_c01.jpg scan_box=212,530,271,573 size=700x510
2026-12-02 08:39:36 UTC  CROP  P15 P15_c01.jpg scan_box=305,520,365,568 size=700x560
2026-12-02 08:39:36 UTC  CROP  P16 P16_c01.jpg scan_box=372,542,428,586 size=700x550
2026-12-02 08:39:37 UTC  CROP  P17 P17_c01.jpg scan_box=422,517,484,560 size=700x485
2026-12-02 08:39:37 UTC  CROP  P18 P18_c01.jpg scan_box=578,514,627,553 size=700x557
2026-12-02 08:39:37 UTC  CROP  P19 P19_c01.jpg scan_box=355,588,413,656 size=597x700
2026-12-02 08:39:58 UTC  CROP  P20 P20_c01.jpg scan_box=1430,492,1572,581 size=700x439 on=page.jpg
2026-12-02 08:41:20 UTC  READINGS  places=19 letters=38 seen_sha256=ab0cbf3fea5ee7ef7689f4083070fbb3fd9918e832831690340c1c2a2184cdc7
2026-12-02 08:42:22 UTC  CROP  P20 P20_c02.jpg scan_box=850,420,909,464 size=700x522
2026-12-02 08:43:43 UTC  APPLY  places=19 changed=4 page_sha256=3131b8d432fe428bdddb31987de77ba61fdac28625100cbd9ced8e61d5357b74 answers_sha256=070acae74d3295432a21efaf4a7fde1833d8554990ba674ee6cd9e401af06180 unknown_commands=0
2026-12-02 08:43:43 UTC  DONE  all conditions hold
2026-12-02 09:15:20 UTC  DONE  all conditions hold
```
