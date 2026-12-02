# How the run worked: Q49_01_49_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_01_49_006

Page: cote 49, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:52 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-02 09:23:04 UTC  CROP  P02 P02_c01.jpg scan_box=1339,317,1627,395 size=700x190
2026-12-02 09:23:04 UTC  CROP  P03 P03_c01.jpg scan_box=1287,395,1367,470 size=700x656
2026-12-02 09:23:05 UTC  CROP  P05 P05_c01.jpg scan_box=409,594,821,688 size=700x160
2026-12-02 09:23:05 UTC  CROP  P07 P07_c01.jpg scan_box=901,823,1047,898 size=700x360
2026-12-02 09:23:05 UTC  CROP  P08 P08_c01.jpg scan_box=1146,826,1214,902 size=626x700
2026-12-02 09:23:05 UTC  CROP  P09 P09_c01.jpg scan_box=497,925,694,1006 size=700x288
2026-12-02 09:23:05 UTC  CROP  P10 P10_c01.jpg scan_box=752,911,1130,1000 size=700x165
2026-12-02 09:23:05 UTC  CROP  P11 P11_c01.jpg scan_box=880,982,1054,1080 size=700x394
2026-12-02 09:23:06 UTC  CROP  P12 P12_c01.jpg scan_box=1508,1111,1590,1188 size=700x657
2026-12-02 09:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=654,1271,819,1369 size=700x416
2026-12-02 09:23:06 UTC  CROP  P15 P15_c01.jpg scan_box=1192,1257,1456,1336 size=700x209
2026-12-02 09:23:07 UTC  CROP  P16 P16_c01.jpg scan_box=864,1602,951,1674 size=700x579
2026-12-02 09:23:07 UTC  CROP  P17 P17_c01.jpg scan_box=962,1588,1109,1647 size=700x281
2026-12-02 09:23:07 UTC  CROP  P18 P18_c01.jpg scan_box=333,1709,494,1773 size=700x278
2026-12-02 09:23:07 UTC  CROP  P19 P19_c01.jpg scan_box=1363,1658,1482,1720 size=700x365
2026-12-02 09:23:07 UTC  CROP  P20 P20_c01.jpg scan_box=438,1797,521,1854 size=700x481
2026-12-02 09:23:07 UTC  CROP  P21 P21_c01.jpg scan_box=554,1793,639,1860 size=700x552
2026-12-02 09:23:08 UTC  CROP  P23 P23_c01.jpg scan_box=1116,1917,1299,2024 size=700x409
2026-12-02 09:23:08 UTC  CROP  P24 P24_c01.jpg scan_box=26,929,253,1193 size=602x700 on=page.jpg
2026-12-02 09:23:08 UTC  CROP  P24 P24_c02.jpg scan_box=26,1105,256,1335 size=700x700 on=page.jpg
2026-12-02 09:24:32 UTC  READINGS  places=19 letters=35 seen_sha256=fec83cb9e1e9698e8130fd6bf0b0c2df8eff079d496ebfaad920756655726f58
2026-12-02 09:27:02 UTC  CROP  P24 P24_c03.jpg scan_box=53,1143,142,1220 size=700x606 on=page.jpg
2026-12-02 09:27:02 UTC  CROP  X01 X01_c01.jpg scan_box=287,1376,888,1484 size=700x126 on=page.jpg
2026-12-02 09:29:09 UTC  APPLY  places=19 changed=9 page_sha256=5a11b06a4e017be84db98856c674b6d8eff717d41a628165f1e938fce954d73b answers_sha256=304ac72499457d85981fbf311d096e7ed0ac3bda16a06f158daf95b6923c7054 unknown_commands=0
2026-12-02 09:29:09 UTC  DONE  all conditions hold
2026-12-02 09:45:20 UTC  DONE  all conditions hold
```
