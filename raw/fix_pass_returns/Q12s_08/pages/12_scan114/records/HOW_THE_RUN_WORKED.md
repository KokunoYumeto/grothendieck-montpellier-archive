# How the run worked: Q12s_08_12_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_08_12_114

Page: cote 12, scan 114. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:32 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=24
2026-12-02 15:42:36 UTC  CROP  P03 P03_c01.jpg scan_box=284,311,729,439 size=700x201
2026-12-02 15:42:36 UTC  CROP  P06 P06_c01.jpg scan_box=507,456,710,555 size=700x341
2026-12-02 15:42:36 UTC  CROP  P07 P07_c01.jpg scan_box=549,631,712,714 size=700x356
2026-12-02 15:42:36 UTC  CROP  P07 P07_c02.jpg scan_box=1195,579,1432,687 size=700x319
2026-12-02 15:42:36 UTC  CROP  P11 P11_c01.jpg scan_box=1381,744,1631,836 size=700x258
2026-12-02 15:42:37 UTC  CROP  P14 P14_c01.jpg scan_box=1030,1255,1213,1350 size=700x363
2026-12-02 15:42:37 UTC  CROP  P15 P15_c01.jpg scan_box=681,1396,885,1471 size=700x257
2026-12-02 15:42:37 UTC  CROP  P18 P18_c01.jpg scan_box=345,1436,891,1570 size=700x172
2026-12-02 15:42:37 UTC  CROP  P19 P19_c01.jpg scan_box=759,1435,1064,1546 size=700x255
2026-12-02 15:42:37 UTC  CROP  P21 P21_c01.jpg scan_box=1084,1694,1587,1753 size=700x82
2026-12-02 15:42:37 UTC  CROP  P22 P22_c01.jpg scan_box=918,1713,1170,1784 size=700x197
2026-12-02 15:42:38 UTC  CROP  P25 P25_c01.jpg scan_box=38,285,270,426 size=700x425
2026-12-02 15:42:38 UTC  CROP  P27 P27_c01.jpg scan_box=53,671,369,812 size=700x312
2026-12-02 15:42:38 UTC  CROP  P28 P28_c01.jpg scan_box=22,731,351,1012 size=700x598
2026-12-02 15:42:38 UTC  CROP  P30 P30_c01.jpg scan_box=41,1715,320,1901 size=700x467 on=G03
2026-12-02 15:43:39 UTC  READINGS  places=13 letters=13 seen_sha256=3134be843fccfe876d36a43446afc0dd38e6a7538dd5948ae1ce4ed2eeeebf74
2026-12-02 15:45:19 UTC  CROP-REFUSED  P06 used=15 cap=15
2026-12-02 15:45:19 UTC  CROP-REFUSED  P21 used=15 cap=15
2026-12-02 15:46:26 UTC  APPLY  places=13 changed=5 page_sha256=d204326a291c4c6ee76a9edfb72dad21f9d5142dcd83af890de3c50bf3872ebb answers_sha256=62f5778e1856e48af7089b97702eda22f12b58d7dbfbc15318a4df66bf88c776 unknown_commands=0
2026-12-02 15:46:26 UTC  DONE  all conditions hold
```
