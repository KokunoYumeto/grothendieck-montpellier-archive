# How the run worked: Q158_03_158_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_03_158_013

Page: cote 158, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:19 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=24
2026-12-02 11:40:59 UTC  CROP  P01 P01_c01.jpg scan_box=184,271,327,377 size=700x519
2026-12-02 11:40:59 UTC  CROP  P02 P02_c01.jpg scan_box=753,239,891,333 size=700x477
2026-12-02 11:40:59 UTC  CROP  P03 P03_c01.jpg scan_box=618,357,750,451 size=700x498
2026-12-02 11:40:59 UTC  CROP  P04 P04_c01.jpg scan_box=601,473,728,527 size=700x298
2026-12-02 11:41:00 UTC  CROP  P05 P05_c01.jpg scan_box=1282,450,1597,556 size=700x236
2026-12-02 11:41:00 UTC  CROP  P07 P07_c01.jpg scan_box=848,633,1187,735 size=700x211
2026-12-02 11:41:00 UTC  CROP  P10 P10_c01.jpg scan_box=1224,753,1382,831 size=700x346
2026-12-02 11:41:00 UTC  CROP  P11 P11_c01.jpg scan_box=656,869,856,974 size=700x368
2026-12-02 11:41:01 UTC  CROP  P12 P12_c01.jpg scan_box=930,875,1114,975 size=700x380
2026-12-02 11:41:01 UTC  CROP  P13 P13_c01.jpg scan_box=1133,852,1533,961 size=700x191
2026-12-02 11:41:01 UTC  CROP  P14 P14_c01.jpg scan_box=279,1031,465,1108 size=700x290
2026-12-02 11:41:01 UTC  CROP  P15 P15_c01.jpg scan_box=937,1077,1207,1246 size=700x438
2026-12-02 11:41:02 UTC  CROP  P15 P15_c02.jpg scan_box=523,1291,777,1484 size=700x532
2026-12-02 11:41:02 UTC  CROP  P16 P16_c01.jpg scan_box=718,1567,976,1668 size=700x274
2026-12-02 11:41:02 UTC  CROP  P17 P17_c01.jpg scan_box=993,1638,1442,1722 size=700x131
2026-12-02 11:41:02 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1690,1664,1780 size=700x292
2026-12-02 11:41:02 UTC  CROP  P20 P20_c01.jpg scan_box=1271,1794,1579,1889 size=700x216
2026-12-02 11:41:03 UTC  CROP  P21 P21_c01.jpg scan_box=821,1994,992,2063 size=700x282
2026-12-02 11:41:03 UTC  CROP  P22 P22_c01.jpg scan_box=459,2174,802,2260 size=700x176
2026-12-02 11:43:02 UTC  READINGS  places=22 letters=44 seen_sha256=bea24b960d70829e892698d24a1a24654ba924aa60011e2b1443e3c5647e6e16
2026-12-02 11:44:35 UTC  CROP  P25 P25_c01.jpg scan_box=43,785,447,1307 size=542x700 on=page.jpg
2026-12-02 11:44:35 UTC  CROP  P25 P25_c02.jpg scan_box=171,653,602,1024 size=700x603 on=page.jpg
2026-12-02 11:44:35 UTC  CROP  P07 P07_c02.jpg scan_box=408,639,722,748 size=700x243
2026-12-02 11:47:52 UTC  APPLY  places=22 changed=3 page_sha256=d41c2250d4a0a5feda80da51dce5ab0c117491867f02d7ce8430bf58e25232ad answers_sha256=7d9b4c3b3bafb50f27971824552a78d68b02322de1e797d83d4b090624b2c6aa unknown_commands=0
2026-12-02 11:47:52 UTC  DONE  all conditions hold
2026-12-02 12:44:41 UTC  DONE  all conditions hold
```
