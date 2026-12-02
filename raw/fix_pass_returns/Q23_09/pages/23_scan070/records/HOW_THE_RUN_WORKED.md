# How the run worked: Q23_09_23_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_09_23_070

Page: cote 23, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:17:08 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-02 13:18:42 UTC  CROP  P01 P01_c01.jpg scan_box=498,64,676,156 size=700x362
2026-12-02 13:18:43 UTC  CROP  P02 P02_c01.jpg scan_box=669,319,896,397 size=700x241
2026-12-02 13:18:43 UTC  CROP  P08 P08_c01.jpg scan_box=433,852,631,910 size=700x205
2026-12-02 13:18:43 UTC  CROP  P11 P11_c01.jpg scan_box=656,1204,940,1293 size=700x219
2026-12-02 13:18:43 UTC  CROP  P12 P12_c01.jpg scan_box=234,1280,348,1366 size=700x528
2026-12-02 13:18:43 UTC  CROP  P13 P13_c01.jpg scan_box=1236,1218,1404,1329 size=700x463
2026-12-02 13:18:44 UTC  CROP  P14 P14_c01.jpg scan_box=702,1347,778,1412 size=700x599
2026-12-02 13:18:44 UTC  CROP  P15 P15_c01.jpg scan_box=822,1347,963,1407 size=700x298
2026-12-02 13:18:44 UTC  CROP  P16 P16_c01.jpg scan_box=474,1403,691,1468 size=700x210
2026-12-02 13:18:44 UTC  CROP  P17 P17_c01.jpg scan_box=439,1552,580,1632 size=700x397 on=G05
2026-12-02 13:18:44 UTC  CROP  P18 P18_c01.jpg scan_box=652,1494,994,1582 size=700x180
2026-12-02 13:18:45 UTC  CROP  P18 P18_c02.jpg scan_box=939,1425,1300,1538 size=700x219
2026-12-02 13:18:45 UTC  CROP  P19 P19_c01.jpg scan_box=874,1479,1238,1609 size=700x250
2026-12-02 13:18:45 UTC  CROP  P21 P21_c01.jpg scan_box=644,1662,809,1740 size=700x331
2026-12-02 13:20:01 UTC  CROP  P10 P10_c01.jpg scan_box=456,1213,584,1295 size=700x448
2026-12-02 13:20:01 UTC  CROP  P22 P22_c01.jpg scan_box=250,1747,523,1828 size=700x208
2026-12-02 13:20:50 UTC  READINGS  places=13 letters=25 seen_sha256=ed5a54d9432b46b42bf97eb69c64018a30df2eab3984bc61f37e3222536be080
2026-12-02 13:24:10 UTC  APPLY  places=13 changed=8 page_sha256=a5422ce6451dbce5e58a583cf7bffcdbbf92eb287fd576056865f0f408c3b437 answers_sha256=78cb8e0766b3bfc601e41b81f6bbf71e6ed86997b807006f35f8fef8da300095 unknown_commands=0
2026-12-02 13:24:10 UTC  DONE  all conditions hold
2026-12-02 13:44:43 UTC  DONE  all conditions hold
```
