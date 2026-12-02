# How the run worked: Q101_02_101_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_02_101_013

Page: cote 101, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:24 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-02 11:52:51 UTC  CROP  P01 P01_c01.jpg scan_box=460,43,628,118 size=700x312
2026-12-02 11:52:51 UTC  CROP  P02 P02_c01.jpg scan_box=416,212,611,370 size=700x567
2026-12-02 11:52:51 UTC  CROP  P02 P02_c02.jpg scan_box=198,295,344,376 size=700x388
2026-12-02 11:52:51 UTC  CROP  P03 P03_c01.jpg scan_box=360,460,689,586 size=700x268
2026-12-02 11:52:51 UTC  CROP  P04 P04_c01.jpg scan_box=229,614,356,681 size=700x369
2026-12-02 11:52:51 UTC  CROP  P04 P04_c02.jpg scan_box=473,574,679,848 size=526x700
2026-12-02 11:52:51 UTC  CROP  P04 P04_c03.jpg scan_box=761,596,1009,832 size=700x666
2026-12-02 11:52:52 UTC  CROP  P05 P05_c01.jpg scan_box=144,698,288,811 size=700x549
2026-12-02 11:52:52 UTC  CROP  P06 P06_c01.jpg scan_box=292,826,369,901 size=700x682
2026-12-02 11:52:52 UTC  CROP  P07 P07_c01.jpg scan_box=617,878,820,966 size=700x303 on=G03
2026-12-02 11:52:52 UTC  CROP  P08 P08_c01.jpg scan_box=217,973,355,1042 size=700x350
2026-12-02 11:52:52 UTC  CROP  P09 P09_c01.jpg scan_box=438,952,603,1033 size=700x344
2026-12-02 11:52:52 UTC  CROP  P09 P09_c02.jpg scan_box=593,1022,832,1090 size=700x199
2026-12-02 11:52:53 UTC  CROP  P10 P10_c01.jpg scan_box=702,1150,850,1222 size=700x341 on=G04
2026-12-02 11:52:53 UTC  CROP  P11 P11_c01.jpg scan_box=401,1255,576,1352 size=700x388 on=G05
2026-12-02 11:52:53 UTC  CROP  P12 P12_c01.jpg scan_box=65,1345,490,1471 size=700x208 on=G05
2026-12-02 11:52:53 UTC  CROP  P13 P13_c01.jpg scan_box=705,1436,898,1841 size=334x700
2026-12-02 11:52:53 UTC  CROP  P13 P13_c02.jpg scan_box=967,1454,1471,1768 size=700x436
2026-12-02 11:55:24 UTC  READINGS  places=13 letters=26 seen_sha256=daf6fc8bd8ba7b42b74fbd43f06093db7f08e99d8e5fe5cdc501f33a72bc835d
2026-12-02 12:00:14 UTC  APPLY  places=13 changed=4 page_sha256=1e3cb4e52cc44862d9ebaf41efb966c009717dea7c490442adfc8a918e28b923 answers_sha256=79c1ffc9584dd90dfa7a1154dcf66f3c8587efce7a61d7b5d5c3cc164fe0ba09 unknown_commands=0
2026-12-02 12:00:14 UTC  DONE  all conditions hold
2026-12-02 12:19:20 UTC  DONE  all conditions hold
```
