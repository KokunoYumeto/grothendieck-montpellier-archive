# How the run worked: Q19_05_19_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_05_19_025

Page: cote 19, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:04:01 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=16
2026-12-02 12:05:29 UTC  CROP  P01 P01_c01.jpg scan_box=731,54,881,123 size=700x322
2026-12-02 12:05:30 UTC  CROP  P01 P01_c02.jpg scan_box=804,265,892,328 size=700x501
2026-12-02 12:05:30 UTC  CROP  P02 P02_c01.jpg scan_box=910,558,1152,625 size=700x194
2026-12-02 12:05:30 UTC  CROP  P02 P02_c02.jpg scan_box=1354,713,1627,796 size=700x213
2026-12-02 12:05:30 UTC  CROP  P03 P03_c01.jpg scan_box=1422,904,1621,971 size=700x236
2026-12-02 12:05:30 UTC  CROP  P04 P04_c01.jpg scan_box=797,985,992,1054 size=700x248
2026-12-02 12:05:31 UTC  CROP  P05 P05_c01.jpg scan_box=739,1235,1307,1330 size=700x117
2026-12-02 12:05:31 UTC  CROP  P06 P06_c01.jpg scan_box=1421,1257,1512,1325 size=700x523
2026-12-02 12:05:31 UTC  CROP  P08 P08_c01.jpg scan_box=967,1459,1105,1514 size=700x279
2026-12-02 12:05:31 UTC  CROP  P09 P09_c01.jpg scan_box=1232,1460,1475,1514 size=700x156
2026-12-02 12:05:31 UTC  CROP  P10 P10_c01.jpg scan_box=1490,1464,1630,1528 size=700x320
2026-12-02 12:05:32 UTC  CROP  P11 P11_c01.jpg scan_box=619,1657,725,1781 size=598x700
2026-12-02 12:05:32 UTC  CROP  P12 P12_c01.jpg scan_box=1077,1620,1171,1702 size=700x611
2026-12-02 12:05:32 UTC  CROP  P13 P13_c01.jpg scan_box=359,1862,712,1932 size=700x139
2026-12-02 12:05:32 UTC  CROP  P14 P14_c01.jpg scan_box=714,1912,861,1979 size=700x319
2026-12-02 12:05:32 UTC  CROP  P15 P15_c01.jpg scan_box=1012,1912,1097,1968 size=700x461
2026-12-02 12:05:33 UTC  CROP  P16 P16_c01.jpg scan_box=1274,1911,1387,1967 size=700x347
2026-12-02 12:06:45 UTC  CROP  P01 P01_c03.jpg scan_box=405,124,482,194 size=700x636
2026-12-02 12:06:45 UTC  CROP  P04 P04_c02.jpg scan_box=577,1055,766,1152 size=700x359
2026-12-02 12:06:45 UTC  CROP  P03 P03_c02.jpg scan_box=313,754,777,825 size=700x107
2026-12-02 12:07:29 UTC  READINGS  places=16 letters=31 seen_sha256=57e0f13d8af630b36bd5dce5c3b7b13b5dbcf27124f2e87c38cb8f9899804169
2026-12-02 12:10:28 UTC  APPLY  places=16 changed=7 page_sha256=bbdb4e449e5809054ce16199be4ac862c09308bc4f3cc149785036e809bc34e0 answers_sha256=a204c63f80604648a36ade874fb4a1fc1b45fc11d14b4545b9894537afce4efa unknown_commands=0
2026-12-02 12:10:28 UTC  DONE  all conditions hold
2026-12-02 12:32:40 UTC  DONE  all conditions hold
```
