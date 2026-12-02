# How the run worked: Q53s_02_53_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_02_53_013

Page: cote 53, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:34:55 UTC  PLACES  places=18 pictures=8 his=0 placed_by_map=41
2026-12-02 15:36:43 UTC  CROP  P01 P01_c01.jpg scan_box=494,248,871,307 size=700x110
2026-12-02 15:36:43 UTC  CROP  P02 P02_c01.jpg scan_box=990,232,1081,309 size=700x592
2026-12-02 15:36:43 UTC  CROP  P03 P03_c01.jpg scan_box=935,315,1005,360 size=700x450
2026-12-02 15:36:43 UTC  CROP  P07 P07_c01.jpg scan_box=275,387,469,448 size=700x220
2026-12-02 15:36:44 UTC  CROP  P09 P09_c01.jpg scan_box=1256,587,1317,642 size=700x631
2026-12-02 15:36:44 UTC  CROP  P13 P13_c01.jpg scan_box=1258,800,1327,855 size=700x558
2026-12-02 15:36:44 UTC  CROP  P18 P18_c01.jpg scan_box=1118,1042,1295,1125 size=700x328
2026-12-02 15:36:44 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1077,1466,1128 size=700x361
2026-12-02 15:36:44 UTC  CROP  P22 P22_c01.jpg scan_box=782,1344,897,1404 size=700x365
2026-12-02 15:36:45 UTC  CROP  P25 P25_c01.jpg scan_box=474,1471,534,1526 size=700x642 on=G05
2026-12-02 15:36:45 UTC  CROP  P27 P27_c01.jpg scan_box=685,1517,752,1566 size=700x512
2026-12-02 15:36:45 UTC  CROP  P30 P30_c01.jpg scan_box=437,1670,658,1733 size=700x200
2026-12-02 15:36:45 UTC  CROP  P31 P31_c01.jpg scan_box=434,1736,503,1785 size=700x497
2026-12-02 15:36:45 UTC  CROP  P33 P33_c01.jpg scan_box=911,1783,1001,1839 size=700x436
2026-12-02 15:36:45 UTC  CROP  P35 P35_c01.jpg scan_box=543,2009,1200,2068 size=700x63
2026-12-02 15:36:46 UTC  CROP  P37 P37_c01.jpg scan_box=1272,2071,1356,2116 size=700x375 on=G07
2026-12-02 15:36:46 UTC  CROP  P38 P38_c01.jpg scan_box=1370,2070,1534,2121 size=700x218
2026-12-02 15:36:46 UTC  CROP  X01 X01_c01.jpg scan_box=970,864,1122,914 size=700x230 on=G03
2026-12-02 15:36:46 UTC  CROP  X02 X02_c01.jpg scan_box=21,1379,314,1589 size=700x502 on=M01
2026-12-02 15:37:58 UTC  CROP  X02 X02_c02.jpg scan_box=11,1345,345,1698 size=662x700 on=page.jpg
2026-12-02 15:38:50 UTC  READINGS  places=18 letters=23 seen_sha256=2f39cabb6ec8819292bedfede4688515f727bbea5ae3f0d3434fa5b4e3428271
2026-12-02 15:43:19 UTC  APPLY  places=18 changed=16 page_sha256=9b434f5b75337bccb1c477653572e09039b6f2a8bfee401b71e0d1b613b1972b answers_sha256=eb9200c7995e512f99321b3d04d628891d1d21d554822a9577b97142c5e1da7a unknown_commands=0
2026-12-02 15:43:19 UTC  DONE  all conditions hold
```
