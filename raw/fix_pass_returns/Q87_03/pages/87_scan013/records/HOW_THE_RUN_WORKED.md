# How the run worked: Q87_03_87_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_03_87_013

Page: cote 87, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 10:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:06 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=11
2026-12-02 09:11:12 UTC  CROP  P01 P01_c01.jpg scan_box=433,509,541,599 size=700x583
2026-12-02 09:11:13 UTC  CROP  P02 P02_c01.jpg scan_box=874,719,1036,848 size=700x557
2026-12-02 09:11:13 UTC  CROP  P02 P02_c02.jpg scan_box=1046,690,1586,821 size=700x170
2026-12-02 09:11:13 UTC  CROP  P03 P03_c01.jpg scan_box=864,1122,954,1192 size=700x544
2026-12-02 09:11:13 UTC  CROP  P04 P04_c01.jpg scan_box=299,1238,472,1339 size=700x409
2026-12-02 09:11:13 UTC  CROP  P05 P05_c01.jpg scan_box=1228,1368,1398,1456 size=700x362
2026-12-02 09:11:13 UTC  CROP  P06 P06_c01.jpg scan_box=366,1493,684,1619 size=700x277
2026-12-02 09:11:14 UTC  CROP  P07 P07_c01.jpg scan_box=559,1629,699,1727 size=700x490
2026-12-02 09:11:14 UTC  CROP  P09 P09_c01.jpg scan_box=988,1725,1202,1799 size=700x242
2026-12-02 09:11:14 UTC  CROP  P10 P10_c01.jpg scan_box=317,1895,770,2010 size=700x178
2026-12-02 09:11:14 UTC  CROP  P11 P11_c01.jpg scan_box=962,2204,1155,2307 size=700x374
2026-12-02 09:11:14 UTC  CROP  P12 P12_c01.jpg scan_box=368,1316,719,1394 size=700x156 on=G01
2026-12-02 09:12:24 UTC  CROP  P02 P02_c03.jpg scan_box=1351,718,1576,813 size=700x296
2026-12-02 09:14:31 UTC  READINGS  places=11 letters=19 seen_sha256=7b6f5df6b4656d8f67d755a6e98779203a40dbf8a244f76e2de5275760890bd8
2026-12-02 09:17:54 UTC  APPLY  places=11 changed=7 page_sha256=1d1ad20de9f17e3629a95d5e25ab22cbd03734446b21f65c1d9532ea1c5d173f answers_sha256=3e28fe650c5d96903bb524673a8dbd0bcd8c60b3008b91ec52848a8136304135 unknown_commands=0
2026-12-02 09:17:54 UTC  DONE  all conditions hold
2026-12-02 10:01:39 UTC  DONE  all conditions hold
```
