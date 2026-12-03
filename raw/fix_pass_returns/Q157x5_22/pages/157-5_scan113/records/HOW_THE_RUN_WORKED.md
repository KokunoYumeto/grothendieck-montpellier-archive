# How the run worked: Q157x5_22_157-5_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_22_157-5_113

Page: cote 157-5, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 16:29:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:17:32 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=9
2026-12-03 16:18:19 UTC  CROP  P01 P01_c01.jpg scan_box=425,352,604,454 size=700x399
2026-12-03 16:18:20 UTC  CROP  P02 P02_c01.jpg scan_box=979,561,1093,651 size=700x553
2026-12-03 16:18:20 UTC  CROP  P02 P02_c02.jpg scan_box=1023,695,1151,787 size=700x503
2026-12-03 16:18:20 UTC  CROP  P03 P03_c01.jpg scan_box=1462,632,1507,685 size=594x700
2026-12-03 16:18:20 UTC  CROP  P06 P06_c01.jpg scan_box=1004,1217,1145,1340 size=700x611
2026-12-03 16:18:20 UTC  CROP  P06 P06_c02.jpg scan_box=1297,1302,1652,1402 size=700x197
2026-12-03 16:18:20 UTC  CROP  P07 P07_c01.jpg scan_box=779,1431,915,1529 size=700x504
2026-12-03 16:18:21 UTC  CROP  P07 P07_c02.jpg scan_box=1053,1400,1259,1482 size=700x279
2026-12-03 16:18:21 UTC  CROP  P08 P08_c01.jpg scan_box=706,1590,800,1679 size=700x663
2026-12-03 16:18:21 UTC  CROP  P08 P08_c02.jpg scan_box=730,1672,835,1749 size=700x513
2026-12-03 16:18:21 UTC  CROP  P09 P09_c01.jpg scan_box=705,1932,820,2006 size=700x450
2026-12-03 16:18:21 UTC  CROP  P09 P09_c02.jpg scan_box=723,2028,831,2134 size=700x687
2026-12-03 16:19:14 UTC  READINGS  places=7 letters=7 seen_sha256=d36f8833d987f1dd8332a43e87d0a293c4f906354bdbc102824b93a465027bd4
2026-12-03 16:21:06 UTC  APPLY  places=7 changed=6 page_sha256=b248b795902e61f53b759d5d0ff59b403c1cc397b5ee9792eccfdf52607e8c37 answers_sha256=03b6755b42994e0550ced6c8f627e389bf9ada1503cc21804633adf5dab92bff unknown_commands=0
2026-12-03 16:21:07 UTC  DONE  all conditions hold
2026-12-03 16:29:52 UTC  DONE  all conditions hold
```
