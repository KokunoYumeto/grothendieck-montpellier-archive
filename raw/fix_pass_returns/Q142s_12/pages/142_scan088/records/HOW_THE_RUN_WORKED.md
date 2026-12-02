# How the run worked: Q142s_12_142_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_12_142_088

Page: cote 142, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:00 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=18
2026-12-02 15:41:35 UTC  CROP  P01 P01_c01.jpg scan_box=299,188,428,282 size=700x510
2026-12-02 15:41:35 UTC  CROP  P02 P02_c01.jpg scan_box=482,309,808,413 size=700x223
2026-12-02 15:41:35 UTC  CROP  P03 P03_c01.jpg scan_box=1251,260,1379,384 size=700x678
2026-12-02 15:41:35 UTC  CROP  P04 P04_c01.jpg scan_box=802,397,951,530 size=700x625
2026-12-02 15:41:35 UTC  CROP  P05 P05_c01.jpg scan_box=310,618,456,716 size=700x470
2026-12-02 15:41:36 UTC  CROP  P06 P06_c01.jpg scan_box=1214,696,1518,810 size=700x262
2026-12-02 15:41:36 UTC  CROP  P07 P07_c01.jpg scan_box=498,816,866,957 size=700x268
2026-12-02 15:41:36 UTC  CROP  P08 P08_c01.jpg scan_box=335,950,789,1080 size=700x200
2026-12-02 15:41:36 UTC  CROP  P08 P08_c02.jpg scan_box=768,945,1017,1077 size=700x371
2026-12-02 15:41:37 UTC  CROP  P09 P09_c01.jpg scan_box=1318,925,1660,1033 size=700x221
2026-12-02 15:41:37 UTC  CROP  P10 P10_c01.jpg scan_box=1032,1031,1228,1162 size=700x468
2026-12-02 15:41:37 UTC  CROP  P11 P11_c01.jpg scan_box=1218,1078,1602,1174 size=700x175
2026-12-02 15:41:37 UTC  CROP  P12 P12_c01.jpg scan_box=579,1338,1051,1456 size=700x175
2026-12-02 15:41:37 UTC  CROP  P13 P13_c01.jpg scan_box=1023,1585,1163,1692 size=700x535
2026-12-02 15:41:38 UTC  CROP  P14 P14_c01.jpg scan_box=677,1748,942,1826 size=700x206
2026-12-02 15:41:38 UTC  CROP  P15 P15_c01.jpg scan_box=345,1878,758,2005 size=700x215
2026-12-02 15:41:38 UTC  CROP  P16 P16_c01.jpg scan_box=497,1995,1035,2117 size=700x159
2026-12-02 15:41:39 UTC  CROP  P17 P17_c01.jpg scan_box=1105,2100,1564,2213 size=700x172
2026-12-02 15:41:39 UTC  CROP  P18 P18_c01.jpg scan_box=778,2212,1595,2315 size=700x88
2026-12-02 15:42:43 UTC  CROP  P18 P18_c02.jpg scan_box=1320,2197,1589,2273 size=700x198
2026-12-02 15:43:20 UTC  READINGS  places=19 letters=38 seen_sha256=12b89c906c4b79a215108f369f5f486fbf3aa86b43d6de7b1142058f39b2e99b
2026-12-02 15:45:02 UTC  APPLY  places=19 changed=3 page_sha256=47b10b74a64477a532aa4f99588ba194acd2f152c47c3c6ee57038065e81b6c1 answers_sha256=b4a0ce22354fe7e5bbae28d215ff57c1b8d9c43d104be7750d03c8ebe5ed8461 unknown_commands=0
2026-12-02 15:45:02 UTC  DONE  all conditions hold
```
