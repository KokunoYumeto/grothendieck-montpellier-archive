# How the run worked: Q29_26_29_171

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_26_29_171

Page: cote 29, scan 171. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:53 UTC  PLACES  places=11 pictures=6 his=2 placed_by_map=14
2026-12-03 15:47:01 UTC  CROP  P01 P01_c01.jpg scan_box=778,93,1016,188 size=700x279
2026-12-03 15:47:01 UTC  CROP  P02 P02_c01.jpg scan_box=749,354,948,489 size=700x475
2026-12-03 15:47:02 UTC  CROP  P03 P03_c01.jpg scan_box=837,415,1247,474 size=700x101
2026-12-03 15:47:02 UTC  CROP  P04 P04_c01.jpg scan_box=857,455,1128,506 size=700x132
2026-12-03 15:47:02 UTC  CROP  P05 P05_c01.jpg scan_box=1481,518,1658,592 size=700x293
2026-12-03 15:47:02 UTC  CROP  P06 P06_c01.jpg scan_box=319,593,603,683 size=700x222
2026-12-03 15:47:03 UTC  CROP  P07 P07_c01.jpg scan_box=1418,805,1684,896 size=700x239
2026-12-03 15:47:03 UTC  CROP  P07 P07_c02.jpg scan_box=944,1205,1097,1297 size=700x421
2026-12-03 15:47:03 UTC  CROP  P08 P08_c01.jpg scan_box=869,1357,1162,1462 size=700x251
2026-12-03 15:47:03 UTC  CROP  P08 P08_c02.jpg scan_box=1253,1366,1457,1474 size=700x371
2026-12-03 15:47:04 UTC  CROP  P09 P09_c01.jpg scan_box=1186,1474,1624,1572 size=700x157
2026-12-03 15:47:04 UTC  CROP  X01 X01_c01.jpg scan_box=673,2085,765,2147 size=700x472 on=G05
2026-12-03 15:47:04 UTC  CROP  P15 P15_c01.jpg scan_box=21,682,365,912 size=700x468
2026-12-03 15:47:43 UTC  CROP  P11 P11_c01.jpg scan_box=768,1768,1087,1883 size=700x252
2026-12-03 15:48:30 UTC  READINGS  places=11 letters=22 seen_sha256=f4974c0982107b979b76d86c0fae2fc30951fdad6a99753c7e554498d41f5c50
2026-12-03 15:50:53 UTC  APPLY  places=11 changed=6 page_sha256=db97f1d8c2962ad89c6c60da70c0065b46b0397c359f82f4b5696ae745d388a0 answers_sha256=a15a18f6b55f4a3894d70caf2db11ec6fa2fc227aaa30c6a260b7003aaef4405 unknown_commands=0
2026-12-03 15:50:53 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:51:12 UTC  CROP  X02 X02_c01.jpg scan_box=1435,1878,1697,1984 size=700x283 on=G05
2026-12-03 15:51:28 UTC  APPLY  places=11 changed=6 page_sha256=db97f1d8c2962ad89c6c60da70c0065b46b0397c359f82f4b5696ae745d388a0 answers_sha256=a15a18f6b55f4a3894d70caf2db11ec6fa2fc227aaa30c6a260b7003aaef4405 unknown_commands=0
2026-12-03 15:51:28 UTC  DONE  all conditions hold
```
