# How the run worked: Q157x5_91_157-5_458

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_91_157-5_458

Page: cote 157-5, scan 458. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:18 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-03 15:15:07 UTC  CROP  P03 P03_c01.jpg scan_box=1035,413,1359,539 size=700x272
2026-12-03 15:15:07 UTC  CROP  P04 P04_c01.jpg scan_box=268,541,658,677 size=700x244
2026-12-03 15:15:07 UTC  CROP  P07 P07_c01.jpg scan_box=1046,788,1309,869 size=700x216
2026-12-03 15:15:07 UTC  CROP  P08 P08_c01.jpg scan_box=395,892,481,982 size=669x700
2026-12-03 15:15:08 UTC  CROP  P09 P09_c01.jpg scan_box=822,801,1005,946 size=700x555
2026-12-03 15:15:08 UTC  CROP  P12 P12_c01.jpg scan_box=759,975,859,1093 size=593x700
2026-12-03 15:15:08 UTC  CROP  P14 P14_c01.jpg scan_box=269,1437,367,1532 size=700x679
2026-12-03 15:15:08 UTC  CROP  P15 P15_c01.jpg scan_box=544,1383,626,1453 size=700x598
2026-12-03 15:15:09 UTC  CROP  P16 P16_c01.jpg scan_box=761,1385,934,1494 size=700x441
2026-12-03 15:15:09 UTC  CROP  P18 P18_c01.jpg scan_box=887,1727,1017,1811 size=700x452
2026-12-03 15:15:09 UTC  CROP  P22 P22_c01.jpg scan_box=443,2204,663,2340 size=700x433
2026-12-03 15:15:09 UTC  CROP  P24 P24_c01.jpg scan_box=20,1525,573,2099 size=674x700 on=page.jpg
2026-12-03 15:15:10 UTC  CROP  P24 P24_c02.jpg scan_box=268,1169,846,1690 size=700x631 on=page.jpg
2026-12-03 15:16:54 UTC  READINGS  places=12 letters=12 seen_sha256=0ed620aa1f815bab8cf41f5bc8288b5a3c2deb05886254f3dfe7ee85a3a17523
2026-12-03 15:18:19 UTC  CROP  P22 P22_c02.jpg scan_box=553,2194,658,2287 size=700x620
2026-12-03 15:22:05 UTC  APPLY  places=12 changed=11 page_sha256=d5e8808faf5eb8d910799946c10594bd5fd4bd4af9c6d536c2495a8f83bfbefc answers_sha256=1ccc6b4954a30e81cc9212568ccabdefc585a70a7e82dcaa802831666c5a2ffd unknown_commands=0
2026-12-03 15:22:05 UTC  DONE  all conditions hold
2026-12-03 15:28:01 UTC  APPLY  places=12 changed=11 page_sha256=28f9995d40d82e2865d487110234933f294a90b1d49b8e0562a25e2f1eea8424 answers_sha256=75efb00c11f0efcb9a095b67de82838e44a514d0c0fa452cc7e4fe95a49e5c3c unknown_commands=0
2026-12-03 15:28:01 UTC  DONE  all conditions hold
2026-12-03 15:28:32 UTC  DONE  all conditions hold
```
