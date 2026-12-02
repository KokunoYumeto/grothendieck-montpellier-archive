# How the run worked: Q121_03_121_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_03_121_030

Page: cote 121, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:42 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=26
2026-12-02 12:44:46 UTC  CROP  P02 P02_c01.jpg scan_box=262,196,345,242 size=700x388
2026-12-02 12:44:46 UTC  CROP  P03 P03_c01.jpg scan_box=191,310,785,380 size=700x82
2026-12-02 12:44:47 UTC  CROP  P04 P04_c01.jpg scan_box=1336,304,1612,365 size=700x155
2026-12-02 12:44:47 UTC  CROP  P05 P05_c01.jpg scan_box=500,374,586,417 size=700x350
2026-12-02 12:44:47 UTC  CROP  P07 P07_c01.jpg scan_box=495,723,893,902 size=700x315
2026-12-02 12:44:47 UTC  CROP  P09 P09_c01.jpg scan_box=1151,1020,1437,1080 size=700x147
2026-12-02 12:44:47 UTC  CROP  P14 P14_c01.jpg scan_box=238,1628,722,1697 size=700x100
2026-12-02 12:44:48 UTC  CROP  P17 P17_c01.jpg scan_box=495,1655,706,1716 size=700x202
2026-12-02 12:44:48 UTC  CROP  P18 P18_c01.jpg scan_box=709,1694,955,1786 size=700x262
2026-12-02 12:44:48 UTC  CROP  P21 P21_c01.jpg scan_box=919,1764,1353,1843 size=700x127
2026-12-02 12:44:48 UTC  CROP  P22 P22_c01.jpg scan_box=607,1853,708,1923 size=700x485
2026-12-02 12:44:49 UTC  CROP  P24 P24_c01.jpg scan_box=622,1914,1331,2033 size=700x117
2026-12-02 12:44:49 UTC  CROP  P25 P25_c01.jpg scan_box=1045,2029,1344,2114 size=700x199
2026-12-02 12:44:49 UTC  CROP  P26 P26_c01.jpg scan_box=580,2187,959,2347 size=700x296
2026-12-02 12:45:53 UTC  CROP  P03 P03_c02.jpg scan_box=658,209,1510,310 size=700x83
2026-12-02 12:47:14 UTC  READINGS  places=15 letters=29 seen_sha256=279b69f8e425a8b199a28eb9e8a25b78b4e80d889f54cfaeba4127df7142365c
2026-12-02 12:48:40 UTC  CROP  P03 P03_c03.jpg scan_box=806,299,1048,363 size=700x185
2026-12-02 12:48:40 UTC  CROP  P07 P07_c02.jpg scan_box=633,724,695,801 size=564x700
2026-12-02 12:48:41 UTC  CROP  X01 X01_c01.jpg scan_box=1192,1686,1277,1752 size=700x544 on=G05
2026-12-02 12:48:41 UTC  CROP  X02 X02_c01.jpg scan_box=981,1331,1171,1411 size=700x295 on=G04
2026-12-02 12:51:15 UTC  APPLY  places=15 changed=9 page_sha256=59918ceec1da1ecf8678d87292e392770522445bf17bea1febe2af4656ef43a0 answers_sha256=b933183266115cf12ad54bf7f6c168bcc0a0c3b749d831d18d0e9e424ea1543b unknown_commands=0
2026-12-02 12:51:15 UTC  DONE  all conditions hold
2026-12-02 13:25:51 UTC  DONE  all conditions hold
```
