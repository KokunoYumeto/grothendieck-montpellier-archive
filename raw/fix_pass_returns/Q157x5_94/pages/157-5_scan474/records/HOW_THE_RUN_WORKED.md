# How the run worked: Q157x5_94_157-5_474

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_94_157-5_474

Page: cote 157-5, scan 474. Written by tools/done.py from out/progress.log, 2026-12-03 16:51:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:30:53 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=11
2026-12-03 16:32:47 UTC  CROP  P01 P01_c01.jpg scan_box=219,65,319,144 size=700x553
2026-12-03 16:32:47 UTC  CROP  P02 P02_c01.jpg scan_box=501,436,587,515 size=700x643
2026-12-03 16:32:47 UTC  CROP  P06 P06_c01.jpg scan_box=557,1365,765,1512 size=700x495
2026-12-03 16:32:48 UTC  CROP  P06 P06_c02.jpg scan_box=776,1393,962,1534 size=700x531
2026-12-03 16:32:48 UTC  CROP  P08 P08_c01.jpg scan_box=583,1965,1141,2148 size=700x230
2026-12-03 16:32:48 UTC  CROP  P10 P10_c01.jpg scan_box=842,2200,1062,2306 size=700x337
2026-12-03 16:32:48 UTC  CROP  P11 P11_c01.jpg scan_box=1325,2201,1526,2339 size=700x481
2026-12-03 16:32:48 UTC  CROP  P12 P12_c01.jpg scan_box=11,1589,383,2096 size=514x700
2026-12-03 16:32:49 UTC  CROP  P12 P12_c02.jpg scan_box=63,1285,495,1677 size=700x635
2026-12-03 16:32:49 UTC  CROP  P12 P12_c03.jpg scan_box=175,1026,599,1378 size=700x581
2026-12-03 16:32:49 UTC  CROP  P12 P12_c04.jpg scan_box=295,866,647,1158 size=700x581
2026-12-03 16:37:54 UTC  READINGS  places=7 letters=7 seen_sha256=ea67739c2af4e457870e33dd7d0babefe11d6f02425b309542c5fb2c18234dba
2026-12-03 16:44:20 UTC  CROP  X01 X01_c01.jpg scan_box=1285,2179,1619,2284 size=700x220 on=G05
2026-12-03 16:46:24 UTC  APPLY  places=7 changed=8 page_sha256=77b634416efc0a37903a99e65a9ceb165def3b331f3dfe8752acc2e6d446ffbd answers_sha256=c26be62a57628906fa756f826c81bf2dc63ba164a501edf8a88e7a67e1b7ba9a unknown_commands=0
2026-12-03 16:46:25 UTC  DONE  all conditions hold
2026-12-03 16:51:01 UTC  DONE  all conditions hold
```
