# How the run worked: Q128_02_128_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_02_128_008

Page: cote 128, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:09 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-02 12:37:50 UTC  CROP  P02 P02_c01.jpg scan_box=1198,402,1338,470 size=700x340
2026-12-02 12:37:51 UTC  CROP  P03 P03_c01.jpg scan_box=382,551,494,643 size=700x575
2026-12-02 12:37:51 UTC  CROP  P04 P04_c01.jpg scan_box=651,570,796,624 size=700x261
2026-12-02 12:37:51 UTC  CROP  P05 P05_c01.jpg scan_box=841,545,951,623 size=700x496
2026-12-02 12:37:51 UTC  CROP  P08 P08_c01.jpg scan_box=617,1156,759,1250 size=700x463
2026-12-02 12:37:52 UTC  CROP  P10 P10_c01.jpg scan_box=1124,1165,1237,1217 size=700x322
2026-12-02 12:37:52 UTC  CROP  P12 P12_c01.jpg scan_box=646,1461,713,1548 size=539x700
2026-12-02 12:37:52 UTC  CROP  P13 P13_c01.jpg scan_box=1030,1448,1169,1532 size=700x423
2026-12-02 12:37:52 UTC  CROP  P14 P14_c01.jpg scan_box=1509,1498,1668,1578 size=700x352
2026-12-02 12:37:53 UTC  CROP  P17 P17_c01.jpg scan_box=1303,1600,1532,1724 size=700x379
2026-12-02 12:39:23 UTC  CROP  P17 P17_c02.jpg scan_box=480,1744,937,1814 size=700x107
2026-12-02 12:39:57 UTC  READINGS  places=12 letters=22 seen_sha256=186f033068c5ae0b8c632665b866d285ca9a498172315e30251987322cf34301
2026-12-02 12:41:04 UTC  CROP  X01 X01_c01.jpg scan_box=673,1093,846,1155 size=700x251 on=G03
2026-12-02 12:41:05 UTC  CROP  P17 P17_c03.jpg scan_box=947,1680,1184,1774 size=700x278
2026-12-02 12:41:05 UTC  CROP  P09 P09_c01.jpg scan_box=954,1171,1103,1227 size=700x263
2026-12-02 12:42:32 UTC  APPLY  places=12 changed=6 page_sha256=c5d19735e3b9162e436ab6e1d09f03bcfd5c38555866cd151c5340f1489911dd answers_sha256=10f543b5da88f1be1aae1e9f806f2121651bf11619a0f592b10101aab3f11115 unknown_commands=0
2026-12-02 12:42:32 UTC  DONE  all conditions hold
2026-12-02 13:10:55 UTC  DONE  all conditions hold
2026-12-02 13:14:56 UTC  DONE  all conditions hold
```
