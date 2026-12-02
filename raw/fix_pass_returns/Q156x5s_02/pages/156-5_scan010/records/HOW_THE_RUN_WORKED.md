# How the run worked: Q156x5s_02_156-5_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_02_156-5_010

Page: cote 156-5, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:01 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=14
2026-12-02 15:45:59 UTC  CROP  P01 P01_c01.jpg scan_box=673,295,782,360 size=700x417
2026-12-02 15:45:59 UTC  CROP  P02 P02_c01.jpg scan_box=294,389,402,476 size=700x564
2026-12-02 15:45:59 UTC  CROP  P02 P02_c02.jpg scan_box=640,482,869,589 size=700x327
2026-12-02 15:45:59 UTC  CROP  P03 P03_c01.jpg scan_box=248,606,433,722 size=700x439
2026-12-02 15:45:59 UTC  CROP  P04 P04_c01.jpg scan_box=1393,585,1573,679 size=700x366
2026-12-02 15:45:59 UTC  CROP  P05 P05_c01.jpg scan_box=317,697,646,803 size=700x226
2026-12-02 15:46:00 UTC  CROP  P06 P06_c01.jpg scan_box=425,777,513,878 size=610x700
2026-12-02 15:46:00 UTC  CROP  P07 P07_c01.jpg scan_box=249,906,352,992 size=700x584
2026-12-02 15:46:00 UTC  CROP  P08 P08_c01.jpg scan_box=334,995,568,1082 size=700x260
2026-12-02 15:46:00 UTC  CROP  P09 P09_c01.jpg scan_box=1426,1064,1648,1165 size=700x318
2026-12-02 15:46:00 UTC  CROP  P10 P10_c01.jpg scan_box=936,1173,1038,1264 size=700x625
2026-12-02 15:46:00 UTC  CROP  P13 P13_c01.jpg scan_box=863,1898,1039,1978 size=700x318
2026-12-02 15:46:01 UTC  CROP  P14 P14_c01.jpg scan_box=1336,2046,1578,2125 size=700x229
2026-12-02 15:46:38 UTC  CROP  X01 X01_c01.jpg scan_box=1146,954,1420,1049 size=700x243 on=G02
2026-12-02 15:47:12 UTC  READINGS  places=12 letters=19 seen_sha256=47cf6a1483a0499e61cac2320141276406097cc5969c127060c8107bced9f166
2026-12-02 15:49:59 UTC  CROP  X04 X04_c01.jpg scan_box=287,1323,437,1376 size=700x247 on=G02
2026-12-02 15:49:59 UTC  CROP  X02 X02_c01.jpg scan_box=1116,1659,1205,1716 size=700x448 on=G03
2026-12-02 15:49:59 UTC  CROP  X03 X03_c01.jpg scan_box=669,1766,753,1832 size=700x550 on=G03
2026-12-02 15:50:56 UTC  APPLY  places=12 changed=10 page_sha256=67a28e8bff087a85d8df3041da0c87cb18bf8f3549ed7933447a12044a5f6fdf answers_sha256=9772f7375e9beb137a858bd1bf27ab515f209968491820f49cd4b2209e20c103 unknown_commands=0
2026-12-02 15:50:56 UTC  DONE  all conditions hold
```
