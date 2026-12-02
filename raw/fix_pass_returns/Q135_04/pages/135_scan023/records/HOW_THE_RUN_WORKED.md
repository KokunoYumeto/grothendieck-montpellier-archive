# How the run worked: Q135_04_135_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_04_135_023

Page: cote 135, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:30 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=15
2026-12-02 09:08:34 UTC  CROP  P01 P01_c01.jpg scan_box=924,217,1136,385 size=700x555
2026-12-02 09:08:35 UTC  CROP  P01 P01_c02.jpg scan_box=806,343,1305,531 size=700x264 on=page.jpg
2026-12-02 09:08:35 UTC  CROP  P03 P03_c01.jpg scan_box=360,742,812,819 size=700x119
2026-12-02 09:08:35 UTC  CROP  P04 P04_c01.jpg scan_box=191,813,722,1317 size=700x664 on=page.jpg
2026-12-02 09:08:35 UTC  CROP  P05 P05_c01.jpg scan_box=751,1107,1344,1187 size=700x94
2026-12-02 09:08:35 UTC  CROP  P05 P05_c02.jpg scan_box=1200,1186,1587,1300 size=700x206
2026-12-02 09:08:35 UTC  CROP  P06 P06_c01.jpg scan_box=1161,1280,1601,1411 size=700x208
2026-12-02 09:08:36 UTC  CROP  P08 P08_c01.jpg scan_box=885,1342,1079,1425 size=700x299
2026-12-02 09:08:36 UTC  CROP  P09 P09_c01.jpg scan_box=1025,1394,1342,1449 size=700x121 on=G04
2026-12-02 09:08:36 UTC  CROP  P10 P10_c01.jpg scan_box=1232,1428,1467,1515 size=700x259 on=G04
2026-12-02 09:08:36 UTC  CROP  P10 P10_c02.jpg scan_box=367,1525,592,1643 size=700x367 on=G04
2026-12-02 09:08:36 UTC  CROP  P13 P13_c01.jpg scan_box=574,1684,906,1801 size=700x247
2026-12-02 09:08:36 UTC  CROP  P14 P14_c01.jpg scan_box=818,1684,968,1805 size=700x565
2026-12-02 09:08:37 UTC  CROP  P15 P15_c01.jpg scan_box=279,1833,754,2040 size=700x305
2026-12-02 09:08:37 UTC  CROP  P15 P15_c02.jpg scan_box=812,1824,1408,1937 size=700x133
2026-12-02 09:09:51 UTC  READINGS  places=12 letters=24 seen_sha256=5201fde658f642496eee77f42f86138a2618f03c5ef01d085f1758f6bf67213a
2026-12-02 09:11:56 UTC  APPLY  places=12 changed=3 page_sha256=9f0f18bb19bea935a3345938f67b87ec4036217269d1226db52af3f2838baf75 answers_sha256=be1bbe7fb511ec55d2ca54c802cbdcf5cc9d2729ffdd4cd604d27484fd1474bb unknown_commands=0
2026-12-02 09:11:56 UTC  DONE  all conditions hold
2026-12-02 09:37:27 UTC  DONE  all conditions hold
```
