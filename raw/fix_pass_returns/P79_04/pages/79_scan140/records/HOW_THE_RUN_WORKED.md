# How the run worked: P79_04_79_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_04_79_140

Page: cote 79, scan 140. Written by tools/done.py from out/progress.log, 2026-12-02 08:35:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:42:39 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=23
2026-12-01 18:44:06 UTC  CROP  P02 P02_c01.jpg scan_box=1134,306,1337,402 size=700x331
2026-12-01 18:44:07 UTC  CROP  P04 P04_c01.jpg scan_box=1504,551,1649,636 size=700x410
2026-12-01 18:44:08 UTC  CROP  P06 P06_c01.jpg scan_box=635,857,944,975 size=700x267
2026-12-01 18:44:09 UTC  CROP  P08 P08_c01.jpg scan_box=1335,916,1661,1044 size=700x275
2026-12-01 18:44:11 UTC  CROP  P09 P09_c01.jpg scan_box=670,1194,962,1292 size=700x235
2026-12-01 18:44:12 UTC  CROP  P10 P10_c01.jpg scan_box=1062,1203,1406,1371 size=700x342
2026-12-01 18:44:12 UTC  CROP  P10 P10_c02.jpg scan_box=1392,1196,1653,1377 size=700x485
2026-12-01 18:44:12 UTC  CROP  P11 P11_c01.jpg scan_box=760,1541,904,1620 size=700x384
2026-12-01 18:44:13 UTC  CROP  P13 P13_c01.jpg scan_box=1293,1492,1526,1588 size=700x288
2026-12-01 18:44:13 UTC  CROP  P14 P14_c01.jpg scan_box=894,1600,1156,1739 size=700x371
2026-12-01 18:44:14 UTC  CROP  P15 P15_c01.jpg scan_box=1293,1575,1676,1665 size=700x164
2026-12-01 18:44:16 UTC  CROP  P21 P21_c01.jpg scan_box=1121,1966,1374,2052 size=700x238
2026-12-01 18:44:20 UTC  CROP  P22 P22_c01.jpg scan_box=474,2110,650,2204 size=700x374
2026-12-01 18:44:21 UTC  CROP  P23 P23_c01.jpg scan_box=1426,2076,1489,2142 size=668x700
2026-12-01 18:44:22 UTC  CROP  P23 P23_c02.jpg scan_box=1187,2076,1248,2148 size=593x700
2026-12-01 18:44:23 UTC  CROP  P24 P24_c01.jpg scan_box=19,742,563,1386 size=591x700
2026-12-01 18:44:24 UTC  CROP  P24 P24_c02.jpg scan_box=245,921,342,1020 size=686x700 on=G02
2026-12-02 08:10:59 UTC  READINGS  places=13 letters=25 seen_sha256=e96179f1db4edee1cbf246fa85ed517c772ee7e0f79dc23290a02dac7feea205
2026-12-02 08:13:46 UTC  APPLY  places=13 changed=6 page_sha256=56d09a2d116a7da97d8ca706468caf425489c4610d7a25a8811a0cc5dd8d5808 answers_sha256=285301d9c3fbfe8beb3111222980baf47929df250f43bffa55595a7963b70215 unknown_commands=0
2026-12-02 08:13:46 UTC  DONE  all conditions hold
2026-12-02 08:35:15 UTC  DONE  all conditions hold
```
