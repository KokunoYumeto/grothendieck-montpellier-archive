# How the run worked: P79_25_79_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_25_79_245

Page: cote 79, scan 245. Written by tools/done.py from out/progress.log, 2026-12-02 08:15:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 2 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:53 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-02 08:09:37 UTC  CROP  P01 P01_c01.jpg scan_box=740,149,1034,229 size=700x190
2026-12-02 08:09:37 UTC  CROP  P02 P02_c01.jpg scan_box=1311,149,1583,242 size=700x239
2026-12-02 08:09:37 UTC  CROP  P03 P03_c01.jpg scan_box=463,215,799,293 size=700x162
2026-12-02 08:09:37 UTC  CROP  P03 P03_c02.jpg scan_box=803,211,1000,290 size=700x281
2026-12-02 08:09:37 UTC  CROP  P05 P05_c01.jpg scan_box=1215,275,1522,358 size=700x189
2026-12-02 08:09:38 UTC  CROP  P07 P07_c01.jpg scan_box=679,547,986,664 size=700x267
2026-12-02 08:09:38 UTC  CROP  P09 P09_c01.jpg scan_box=1330,837,1436,915 size=700x515
2026-12-02 08:09:38 UTC  CROP  P10 P10_c01.jpg scan_box=553,1037,850,1162 size=700x295
2026-12-02 08:09:38 UTC  CROP  P10 P10_c02.jpg scan_box=882,988,1264,1081 size=700x170
2026-12-02 08:09:38 UTC  CROP  P12 P12_c01.jpg scan_box=255,1247,389,1321 size=700x387
2026-12-02 08:09:39 UTC  CROP  P13 P13_c01.jpg scan_box=529,1230,618,1299 size=700x543
2026-12-02 08:09:39 UTC  CROP  P14 P14_c01.jpg scan_box=1201,1197,1436,1296 size=700x295
2026-12-02 08:09:39 UTC  CROP  P15 P15_c01.jpg scan_box=253,1305,415,1403 size=700x423
2026-12-02 08:09:39 UTC  CROP  P16 P16_c01.jpg scan_box=708,1402,1218,1552 size=700x206
2026-12-02 08:09:39 UTC  CROP  P18 P18_c01.jpg scan_box=1009,1546,1212,1659 size=700x390
2026-12-02 08:09:40 UTC  CROP  P20 P20_c01.jpg scan_box=1334,1658,1583,1755 size=700x273
2026-12-02 08:09:40 UTC  CROP  P21 P21_c01.jpg scan_box=704,1858,817,1950 size=700x570
2026-12-02 08:09:40 UTC  CROP  P22 P22_c01.jpg scan_box=1346,1881,1565,2007 size=700x403
2026-12-02 08:09:40 UTC  CROP  P23 P23_c01.jpg scan_box=1385,1959,1501,2050 size=700x549
2026-12-02 08:09:40 UTC  CROP  P23 P23_c02.jpg scan_box=507,2070,1127,2197 size=700x143
2026-12-02 08:09:40 UTC  CROP  P23 P23_c03.jpg scan_box=1174,2079,1418,2163 size=700x241
2026-12-02 08:09:41 UTC  CROP  P24 P24_c01.jpg scan_box=728,2231,901,2306 size=700x303
2026-12-02 08:11:32 UTC  READINGS  places=18 letters=36 seen_sha256=150233e86ee735d072f6852211396dccf588260054b55f2ae1f4567ac7e8a528
2026-12-02 08:13:11 UTC  CROP  P10 P10_c03.jpg scan_box=1153,980,1258,1068 size=700x587
2026-12-02 08:13:11 UTC  CROP  P03 P03_c03.jpg scan_box=536,229,659,293 size=700x364
2026-12-02 08:15:29 UTC  APPLY  places=18 changed=5 page_sha256=3f4dc946d9f6cd1863298f37ffe7ce71043c8e6c0dd36510b33b770c8a3e16cd answers_sha256=d78471c9d4f26093434968b69efd9cb29f44bd956af748d82cdc25dfcb20b1a9 unknown_commands=0
2026-12-02 08:15:29 UTC  DONE  all conditions hold
```
