# How the run worked: Q157x1_25_157-1_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_25_157-1_124

Page: cote 157-1, scan 124. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:07 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=7
2026-12-03 15:19:16 UTC  CROP  P01 P01_c01.jpg scan_box=767,402,843,476 size=700x682
2026-12-03 15:19:16 UTC  CROP  P02 P02_c01.jpg scan_box=411,1294,518,1376 size=700x536
2026-12-03 15:19:17 UTC  CROP  P02 P02_c02.jpg scan_box=787,1258,877,1335 size=700x599
2026-12-03 15:19:17 UTC  CROP  P03 P03_c01.jpg scan_box=229,1584,301,1653 size=700x671
2026-12-03 15:19:17 UTC  CROP  P05 P05_c01.jpg scan_box=419,1895,546,1968 size=700x402
2026-12-03 15:19:17 UTC  CROP  P06 P06_c01.jpg scan_box=448,1949,551,2020 size=700x483
2026-12-03 15:19:18 UTC  CROP  P08 P08_c01.jpg scan_box=3,1397,212,1548 size=700x506 on=G02
2026-12-03 15:19:18 UTC  CROP  P09 P09_c01.jpg scan_box=1145,1181,1372,1282 size=700x311 on=G02
2026-12-03 15:19:18 UTC  CROP  P10 P10_c01.jpg scan_box=1149,1336,1363,1447 size=700x363
2026-12-03 15:20:17 UTC  CROP  P01 P01_c02.jpg scan_box=835,395,1003,507 size=700x467 on=page.jpg
2026-12-03 15:20:17 UTC  CROP  P07 P07_c01.jpg scan_box=1073,2166,1201,2226 size=700x328
2026-12-03 15:20:59 UTC  READINGS  places=8 letters=8 seen_sha256=fa465fb07926ed1027d288fe480b7f5f1c988aa6d85e614adb482c6762859cfd
2026-12-03 15:23:35 UTC  APPLY  places=8 changed=6 page_sha256=837e633b75c7df7af7519dd7a0528aa8f473b7881ef35533b4509c283b6e7835 answers_sha256=50eb7ce5940529e51f8312b61c480ee464622c2bc90ad39a7b62dca54c52554a unknown_commands=0
2026-12-03 15:23:36 UTC  DONE  all conditions hold
```
