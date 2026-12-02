# How the run worked: Q10sm_01_10_197

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10sm_01_10_197

Page: cote 10, scan 197. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:02 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=22
2026-12-02 15:56:12 UTC  CROP  P05 P05_c01.jpg scan_box=533,541,1033,631 size=700x126
2026-12-02 15:56:13 UTC  CROP  P06 P06_c01.jpg scan_box=756,667,1146,768 size=700x181
2026-12-02 15:56:13 UTC  CROP  P07 P07_c01.jpg scan_box=369,790,459,877 size=700x677 on=G02
2026-12-02 15:56:13 UTC  CROP  P08 P08_c01.jpg scan_box=557,899,1074,1004 size=700x142
2026-12-02 15:56:13 UTC  CROP  P11 P11_c01.jpg scan_box=1482,1129,1579,1198 size=700x498
2026-12-02 15:56:13 UTC  CROP  P13 P13_c01.jpg scan_box=552,1380,791,1482 size=700x299
2026-12-02 15:56:14 UTC  CROP  P13 P13_c02.jpg scan_box=1213,1361,1514,1445 size=700x195
2026-12-02 15:56:14 UTC  CROP  P14 P14_c01.jpg scan_box=604,1511,806,1572 size=700x211
2026-12-02 15:56:14 UTC  CROP  P17 P17_c01.jpg scan_box=925,1683,1069,1774 size=700x442
2026-12-02 15:56:14 UTC  CROP  P18 P18_c01.jpg scan_box=508,1889,1216,2007 size=700x117
2026-12-02 15:56:14 UTC  CROP  P20 P20_c01.jpg scan_box=528,2062,963,2138 size=700x122
2026-12-02 15:56:14 UTC  CROP  P21 P21_c01.jpg scan_box=1293,2050,1363,2102 size=700x520
2026-12-02 15:56:15 UTC  CROP  P22 P22_c01.jpg scan_box=1370,2043,1546,2103 size=700x239
2026-12-02 15:57:26 UTC  CROP  X01 X01_c01.jpg scan_box=1087,2049,1262,2120 size=700x284 on=G04
2026-12-02 15:57:59 UTC  READINGS  places=12 letters=15 seen_sha256=577b0d89f48aeea8be4a69715a63e146d4ab6dfbef90e14410ed4cedaa17009e
2026-12-02 16:01:42 UTC  APPLY  places=12 changed=7 page_sha256=024bc0c1d6fc733aa18abded24fda49288e40951c3f1c25814bc4fe2af3b4c5c answers_sha256=804aff9e8233ce6d486bb660c43be68a9ff339212771d9613e76d1074d66ebf6 unknown_commands=0
2026-12-02 16:01:42 UTC  DONE  all conditions hold
```
