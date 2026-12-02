# How the run worked: Q84_07_84_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_07_84_089

Page: cote 84, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:26 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=26
2026-12-02 12:31:32 UTC  CROP  P05 P05_c01.jpg scan_box=240,347,717,447 size=700x147
2026-12-02 12:31:32 UTC  CROP  P05 P05_c02.jpg scan_box=730,346,1188,438 size=700x141
2026-12-02 12:31:32 UTC  CROP  P06 P06_c01.jpg scan_box=1211,338,1384,425 size=700x352
2026-12-02 12:31:32 UTC  CROP  P10 P10_c01.jpg scan_box=656,858,1033,1002 size=700x267
2026-12-02 12:31:33 UTC  CROP  P12 P12_c01.jpg scan_box=542,1019,639,1109 size=700x649
2026-12-02 12:31:33 UTC  CROP  P16 P16_c01.jpg scan_box=135,1252,499,1388 size=700x262 on=page.jpg
2026-12-02 12:31:33 UTC  CROP  P18 P18_c01.jpg scan_box=462,1407,834,1506 size=700x186
2026-12-02 12:31:33 UTC  CROP  P18 P18_c02.jpg scan_box=477,1510,876,1614 size=700x182
2026-12-02 12:31:34 UTC  CROP  P20 P20_c01.jpg scan_box=1363,1618,1621,1705 size=700x236
2026-12-02 12:31:34 UTC  CROP  P22 P22_c01.jpg scan_box=804,1728,1115,1829 size=700x227
2026-12-02 12:31:34 UTC  CROP  P23 P23_c01.jpg scan_box=599,1931,991,2107 size=700x314
2026-12-02 12:31:34 UTC  CROP  P25 P25_c01.jpg scan_box=1300,2093,1552,2176 size=700x231
2026-12-02 12:31:34 UTC  CROP  P27 P27_c01.jpg scan_box=123,1112,447,1472 size=630x700
2026-12-02 12:31:35 UTC  CROP  P27 P27_c02.jpg scan_box=364,842,745,1253 size=649x700
2026-12-02 12:31:35 UTC  CROP  P27 P27_c03.jpg scan_box=25,1520,499,1921 size=700x592 on=G04
2026-12-02 12:31:35 UTC  CROP  P27 P27_c04.jpg scan_box=26,2027,345,2303 size=700x606 on=G05
2026-12-02 12:31:35 UTC  CROP  X01 X01_c01.jpg scan_box=658,233,749,321 size=700x677 on=G01
2026-12-02 12:34:43 UTC  READINGS  places=16 letters=32 seen_sha256=d0cae47801207d50de7fd9d0ecf2f5a59977b77a6442b73ee0247e430197817d
2026-12-02 12:37:10 UTC  CROP  P11 P11_c01.jpg scan_box=1264,873,1450,988 size=700x433
2026-12-02 12:37:10 UTC  CROP  P16 P16_c02.jpg scan_box=43,1224,531,1396 size=700x247 on=page.jpg
2026-12-02 12:37:10 UTC  CROP  P27 P27_c05.jpg scan_box=25,694,460,1094 size=700x644
2026-12-02 12:37:11 UTC  CROP  X02 X02_c01.jpg scan_box=339,1009,554,1095 size=700x280 on=G03
2026-12-02 12:40:39 UTC  APPLY  places=16 changed=9 page_sha256=2f12231531fe8e45b5a6f80357feb746051f8fa9cbe198741d86bbd1a4522c24 answers_sha256=6d629c93f188c82e9433b677c9472c093eb3b2a5f8a7de46b7289d241921d647 unknown_commands=0
2026-12-02 12:40:40 UTC  DONE  all conditions hold
2026-12-02 13:00:39 UTC  DONE  all conditions hold
```
