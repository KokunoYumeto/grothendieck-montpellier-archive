# How the run worked: Q76_04_76_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_04_76_021

Page: cote 76, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:05 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=29
2026-12-02 11:37:10 UTC  CROP  P01 P01_c01.jpg scan_box=303,77,383,147 size=700x612
2026-12-02 11:37:10 UTC  CROP  P02 P02_c01.jpg scan_box=1027,93,1142,162 size=700x420
2026-12-02 11:37:11 UTC  CROP  P04 P04_c01.jpg scan_box=648,249,853,350 size=700x345
2026-12-02 11:37:11 UTC  CROP  P04 P04_c02.jpg scan_box=1016,256,1483,342 size=700x129
2026-12-02 11:37:11 UTC  CROP  P06 P06_c01.jpg scan_box=1172,348,1252,428 size=700x700
2026-12-02 11:37:11 UTC  CROP  P07 P07_c01.jpg scan_box=389,458,467,519 size=700x547
2026-12-02 11:37:11 UTC  CROP  P08 P08_c01.jpg scan_box=319,505,1114,583 size=700x69
2026-12-02 11:37:11 UTC  CROP  P15 P15_c01.jpg scan_box=1106,1292,1258,1439 size=700x677
2026-12-02 11:37:12 UTC  CROP  P20 P20_c01.jpg scan_box=685,1649,1138,1741 size=700x142
2026-12-02 11:37:12 UTC  CROP  P21 P21_c01.jpg scan_box=276,1759,410,1844 size=700x444
2026-12-02 11:37:12 UTC  CROP  P22 P22_c01.jpg scan_box=659,1737,992,1812 size=700x158
2026-12-02 11:37:12 UTC  CROP  P23 P23_c01.jpg scan_box=531,1782,826,1892 size=700x261
2026-12-02 11:37:12 UTC  CROP  P25 P25_c01.jpg scan_box=737,1930,965,2010 size=700x246
2026-12-02 11:37:57 UTC  READINGS  places=12 letters=22 seen_sha256=dec179eb256d21a226cf8b490c52a3b85ec114c1172868be1b2e2af9f85096d3
2026-12-02 11:38:31 UTC  CROP  P08 P08_c02.jpg scan_box=899,503,1104,559 size=700x191
2026-12-02 11:38:31 UTC  CROP  X01 X01_c01.jpg scan_box=972,164,1270,244 size=700x188 on=G01
2026-12-02 11:39:52 UTC  APPLY  places=12 changed=4 page_sha256=3de0a24714292a7132fae21b768057e8494318baa04a7459fe09c0b9d02b6060 answers_sha256=27460810140c156ba36b1a73c05af2b75931f611e6ba80b56bb276097d376bab unknown_commands=0
2026-12-02 11:39:52 UTC  DONE  all conditions hold
2026-12-02 12:05:25 UTC  APPLY  places=12 changed=4 page_sha256=3de0a24714292a7132fae21b768057e8494318baa04a7459fe09c0b9d02b6060 answers_sha256=36305517e6c9ec379679bdc06953d4739f73229931d29209d3639f8fb544af94 unknown_commands=0
2026-12-02 12:05:25 UTC  DONE  all conditions hold
2026-12-02 12:07:24 UTC  APPLY  places=12 changed=4 page_sha256=3de0a24714292a7132fae21b768057e8494318baa04a7459fe09c0b9d02b6060 answers_sha256=9242a5a9f7d98e797f67cd46ca461310b75c7c9d157950604e7959a6047d6e1e unknown_commands=0
2026-12-02 12:07:24 UTC  DONE  all conditions hold
2026-12-02 12:11:13 UTC  DONE  all conditions hold
```
