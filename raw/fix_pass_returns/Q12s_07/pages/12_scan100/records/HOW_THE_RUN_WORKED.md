# How the run worked: Q12s_07_12_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_07_12_100

Page: cote 12, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 15:41:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:37:53 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=19
2026-12-02 15:38:45 UTC  CROP  P01 P01_c01.jpg scan_box=1364,301,1475,349 size=700x303
2026-12-02 15:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=625,352,714,437 size=700x669
2026-12-02 15:38:47 UTC  CROP  P03 P03_c01.jpg scan_box=833,350,1243,428 size=700x133
2026-12-02 15:38:47 UTC  CROP  P03 P03_c02.jpg scan_box=1250,341,1468,387 size=700x148
2026-12-02 15:38:47 UTC  CROP  P06 P06_c01.jpg scan_box=1193,801,1307,900 size=700x608
2026-12-02 15:38:48 UTC  CROP  P08 P08_c01.jpg scan_box=1341,1150,1604,1276 size=700x335 on=page.jpg
2026-12-02 15:38:48 UTC  CROP  P12 P12_c01.jpg scan_box=1343,1423,1419,1500 size=691x700
2026-12-02 15:38:49 UTC  CROP  P14 P14_c01.jpg scan_box=935,1690,1072,1752 size=700x317
2026-12-02 15:38:49 UTC  CROP  P15 P15_c01.jpg scan_box=1293,1687,1465,1749 size=700x252
2026-12-02 15:38:50 UTC  CROP  P16 P16_c01.jpg scan_box=279,1766,487,1846 size=700x269
2026-12-02 15:39:38 UTC  READINGS  places=9 letters=12 seen_sha256=944fe4dd6f35ede320a2a9d9cea2c3750fdc032b8fe19012732d2fc8dba6a66a
2026-12-02 15:40:22 UTC  CROP  P08 P08_c02.jpg scan_box=373,1200,481,1278 size=700x506
2026-12-02 15:40:23 UTC  CROP  P08 P08_c03.jpg scan_box=795,1200,903,1277 size=700x499
2026-12-02 15:40:23 UTC  CROP  P01 P01_c02.jpg scan_box=346,441,469,497 size=700x319 on=G02
2026-12-02 15:41:47 UTC  APPLY  places=9 changed=3 page_sha256=e671334c8d0ebe7d15bf8bb3ecf55b0b0ce8f101c09127e9137beafa206c3f82 answers_sha256=fda751b098ef11a60d66e512ad18f0f8476e297f66353ba0149c6efc539f8bc7 unknown_commands=0
2026-12-02 15:41:47 UTC  DONE  all conditions hold
```
