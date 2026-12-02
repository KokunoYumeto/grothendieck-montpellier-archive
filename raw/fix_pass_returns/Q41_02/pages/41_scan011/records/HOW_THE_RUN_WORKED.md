# How the run worked: Q41_02_41_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q41_02_41_011

Page: cote 41, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:44 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=22
2026-12-02 08:34:52 UTC  CROP  P01 P01_c01.jpg scan_box=318,88,521,173 size=700x293
2026-12-02 08:34:52 UTC  CROP  P03 P03_c01.jpg scan_box=1146,164,1247,217 size=700x367
2026-12-02 08:34:52 UTC  CROP  P04 P04_c01.jpg scan_box=642,252,870,343 size=700x279
2026-12-02 08:34:53 UTC  CROP  P06 P06_c01.jpg scan_box=557,362,707,426 size=700x299
2026-12-02 08:34:53 UTC  CROP  P07 P07_c01.jpg scan_box=1002,405,1239,495 size=700x266
2026-12-02 08:34:53 UTC  CROP  P08 P08_c01.jpg scan_box=1172,475,1449,570 size=700x240
2026-12-02 08:34:53 UTC  CROP  P09 P09_c01.jpg scan_box=1096,624,1621,717 size=700x124
2026-12-02 08:34:53 UTC  CROP  P10 P10_c01.jpg scan_box=380,845,498,917 size=700x427
2026-12-02 08:34:53 UTC  CROP  P11 P11_c01.jpg scan_box=378,928,531,1011 size=700x380
2026-12-02 08:34:54 UTC  CROP  P12 P12_c01.jpg scan_box=711,910,809,1003 size=700x664
2026-12-02 08:34:54 UTC  CROP  P13 P13_c01.jpg scan_box=826,911,991,993 size=700x348
2026-12-02 08:34:54 UTC  CROP  P14 P14_c01.jpg scan_box=710,1100,1287,1174 size=700x90
2026-12-02 08:34:54 UTC  CROP  P15 P15_c01.jpg scan_box=606,1331,818,1407 size=700x251
2026-12-02 08:34:54 UTC  CROP  P16 P16_c01.jpg scan_box=427,1423,657,1495 size=700x219
2026-12-02 08:34:55 UTC  CROP  P17 P17_c01.jpg scan_box=1222,1396,1344,1461 size=700x373
2026-12-02 08:34:55 UTC  CROP  P18 P18_c01.jpg scan_box=451,1519,549,1584 size=700x464
2026-12-02 08:34:55 UTC  CROP  P20 P20_c01.jpg scan_box=913,1556,1023,1628 size=700x458
2026-12-02 08:35:59 UTC  CROP  P19 P19_c01.jpg scan_box=517,1563,719,1651 size=700x305 on=page.jpg
2026-12-02 08:35:59 UTC  CROP  P21 P21_c01.jpg scan_box=448,1765,590,1879 size=700x562 on=page.jpg
2026-12-02 08:36:37 UTC  READINGS  places=19 letters=38 seen_sha256=99d1423705446a2def878e37050f18b760c5a247e314c6ec6566944593db7f91
2026-12-02 08:38:08 UTC  CROP  P09 P09_c02.jpg scan_box=1283,642,1454,699 size=700x233
2026-12-02 08:39:30 UTC  APPLY  places=19 changed=6 page_sha256=fdc005ad71b9d778d53b60ba122cfd4f344a9386b9cc7b062562faaf31a9b34f answers_sha256=a6775dbfb03ce7242a243ff406f4da9df943731d081946112827e93184a9afd6 unknown_commands=0
2026-12-02 08:39:30 UTC  DONE  all conditions hold
2026-12-02 09:01:45 UTC  DONE  all conditions hold
```
