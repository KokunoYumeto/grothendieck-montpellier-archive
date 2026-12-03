# How the run worked: Q64_28_64_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_28_64_098

Page: cote 64, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:39 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=19
2026-12-03 15:34:54 UTC  CROP  P01 P01_c01.jpg scan_box=592,53,722,123 size=700x377
2026-12-03 15:34:55 UTC  CROP  P02 P02_c01.jpg scan_box=545,129,1024,209 size=700x117
2026-12-03 15:34:55 UTC  CROP  P02 P02_c02.jpg scan_box=1338,218,1525,290 size=700x270
2026-12-03 15:34:55 UTC  CROP  P02 P02_c03.jpg scan_box=823,292,1316,382 size=700x128
2026-12-03 15:34:55 UTC  CROP  P03 P03_c01.jpg scan_box=1257,401,1587,495 size=700x199
2026-12-03 15:34:56 UTC  CROP  P04 P04_c01.jpg scan_box=683,586,1085,664 size=700x136
2026-12-03 15:34:56 UTC  CROP  P05 P05_c01.jpg scan_box=1105,579,1431,651 size=700x155
2026-12-03 15:34:56 UTC  CROP  P06 P06_c01.jpg scan_box=1110,472,1574,595 size=700x186
2026-12-03 15:34:56 UTC  CROP  P07 P07_c01.jpg scan_box=660,639,771,737 size=700x618
2026-12-03 15:34:57 UTC  CROP  P09 P09_c01.jpg scan_box=542,771,1050,944 size=700x238
2026-12-03 15:34:57 UTC  CROP  P09 P09_c02.jpg scan_box=1169,760,1481,889 size=700x289
2026-12-03 15:34:57 UTC  CROP  P11 P11_c01.jpg scan_box=794,1135,1203,1229 size=700x161
2026-12-03 15:34:57 UTC  CROP  P15 P15_c01.jpg scan_box=519,1454,890,1690 size=700x445
2026-12-03 15:34:58 UTC  CROP  P15 P15_c02.jpg scan_box=889,1409,1318,1622 size=700x348
2026-12-03 15:34:58 UTC  CROP  P16 P16_c01.jpg scan_box=590,1705,1036,1882 size=700x278
2026-12-03 15:34:58 UTC  CROP  P19 P19_c01.jpg scan_box=313,2231,561,2326 size=700x268
2026-12-03 15:34:59 UTC  CROP  P20 P20_c01.jpg scan_box=19,253,422,457 size=700x354
2026-12-03 15:34:59 UTC  CROP  P20 P20_c02.jpg scan_box=38,353,445,579 size=700x389
2026-12-03 15:36:33 UTC  CROP  P20 P20_c03.jpg scan_box=62,421,420,579 size=700x309
2026-12-03 15:37:10 UTC  READINGS  places=13 letters=26 seen_sha256=1d8dd1411280d29d511e4653d3a7221b21542d24085ec47e8b3585484e0bedca
2026-12-03 15:38:58 UTC  CROP-REFUSED  P06 used=19 cap=19
2026-12-03 15:41:17 UTC  APPLY  places=13 changed=6 page_sha256=88f88a5588766889691ec3140a5c0224156f513886e1bc8f84c7e4dcac21b2cf answers_sha256=7925bd9b56e99cc2f3d2e26804a6d46fb6c7f96c98269b69130bda8d4f579174 unknown_commands=0
2026-12-03 15:41:17 UTC  DONE  all conditions hold
2026-12-03 16:08:00 UTC  DONE  all conditions hold
```
