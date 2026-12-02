# How the run worked: Q23_09_23_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_09_23_068

Page: cote 23, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:18 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=17
2026-12-02 13:12:38 UTC  CROP  P01 P01_c01.jpg scan_box=245,56,941,166 size=700x111
2026-12-02 13:12:38 UTC  CROP  P02 P02_c01.jpg scan_box=789,142,1057,232 size=700x235
2026-12-02 13:12:38 UTC  CROP  P03 P03_c01.jpg scan_box=250,217,429,313 size=700x375
2026-12-02 13:12:39 UTC  CROP  P05 P05_c01.jpg scan_box=404,365,587,437 size=700x275
2026-12-02 13:12:39 UTC  CROP  P06 P06_c01.jpg scan_box=497,493,630,580 size=700x458
2026-12-02 13:12:39 UTC  CROP  P07 P07_c01.jpg scan_box=233,580,726,642 size=700x88
2026-12-02 13:12:39 UTC  CROP  P08 P08_c01.jpg scan_box=734,727,813,790 size=700x558
2026-12-02 13:12:39 UTC  CROP  P09 P09_c01.jpg scan_box=671,746,895,849 size=700x322
2026-12-02 13:12:39 UTC  CROP  P11 P11_c01.jpg scan_box=206,896,473,965 size=700x181
2026-12-02 13:12:39 UTC  CROP  P12 P12_c01.jpg scan_box=507,934,586,1005 size=700x629
2026-12-02 13:12:40 UTC  CROP  P13 P13_c01.jpg scan_box=440,1377,587,1434 size=700x271
2026-12-02 13:12:40 UTC  CROP  P14 P14_c01.jpg scan_box=960,1351,1035,1412 size=700x569
2026-12-02 13:12:40 UTC  CROP  P15 P15_c01.jpg scan_box=505,1390,943,1504 size=700x182
2026-12-02 13:12:40 UTC  CROP  P16 P16_c01.jpg scan_box=909,1418,981,1476 size=700x564
2026-12-02 13:12:40 UTC  CROP  P17 P17_c01.jpg scan_box=802,1489,945,1550 size=700x299
2026-12-02 13:14:08 UTC  CROP  P15 P15_c02.jpg scan_box=506,1436,664,1487 size=700x226
2026-12-02 13:15:32 UTC  READINGS  places=15 letters=29 seen_sha256=ca57102fd461843acc821278a4397208cce8e5a2af8607177da358cd5753cd9b
2026-12-02 13:17:07 UTC  APPLY  places=15 changed=1 page_sha256=e6e41f43de4b57b0bdb7e3fe442f5c90b8afb2fd43760ed8953d14f81a8373a5 answers_sha256=3fc643bac5bca5d5f0941dab471af90f6ca21a6ac71b547b1599424147decaa0 unknown_commands=0
2026-12-02 13:17:08 UTC  DONE  all conditions hold
2026-12-02 13:44:43 UTC  DONE  all conditions hold
```
