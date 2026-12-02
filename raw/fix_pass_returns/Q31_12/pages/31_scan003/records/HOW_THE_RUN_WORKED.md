# How the run worked: Q31_12_31_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_12_31_003

Page: cote 31, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:53:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: P20 (none (G02 x0.83)).

## The log

```
2026-12-02 12:20:34 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=28
2026-12-02 12:21:40 UTC  CROP  P01 P01_c01.jpg scan_box=553,139,642,208 size=700x543
2026-12-02 12:21:40 UTC  CROP  P03 P03_c01.jpg scan_box=236,372,440,444 size=700x247
2026-12-02 12:21:40 UTC  CROP  P04 P04_c01.jpg scan_box=676,453,884,538 size=700x286
2026-12-02 12:21:40 UTC  CROP  P05 P05_c01.jpg scan_box=397,571,509,656 size=700x531
2026-12-02 12:21:41 UTC  CROP  P06 P06_c01.jpg scan_box=638,560,825,627 size=700x251
2026-12-02 12:21:41 UTC  CROP  P08 P08_c01.jpg scan_box=152,611,394,730 size=700x344 on=page.jpg
2026-12-02 12:21:41 UTC  CROP  P09 P09_c01.jpg scan_box=616,605,1192,680 size=700x91
2026-12-02 12:21:41 UTC  CROP  P10 P10_c01.jpg scan_box=1422,615,1624,686 size=700x246
2026-12-02 12:21:41 UTC  CROP  P12 P12_c01.jpg scan_box=461,926,689,996 size=700x215
2026-12-02 12:21:42 UTC  CROP  P15 P15_c01.jpg scan_box=857,970,1115,1069 size=700x269
2026-12-02 12:21:42 UTC  CROP  P17 P17_c01.jpg scan_box=283,1131,541,1217 size=700x233
2026-12-02 12:21:42 UTC  CROP  P18 P18_c01.jpg scan_box=574,1065,835,1186 size=700x325
2026-12-02 12:21:42 UTC  CROP  P21 P21_c01.jpg scan_box=586,1242,729,1349 size=700x524
2026-12-02 12:21:42 UTC  CROP  P21 P21_c02.jpg scan_box=1171,1214,1273,1297 size=700x570
2026-12-02 12:21:42 UTC  CROP  P22 P22_c01.jpg scan_box=718,1292,1277,1418 size=700x158
2026-12-02 12:21:43 UTC  CROP  P23 P23_c01.jpg scan_box=1186,1440,1278,1490 size=700x380
2026-12-02 12:21:43 UTC  CROP  P24 P24_c01.jpg scan_box=1276,1411,1405,1508 size=700x526
2026-12-02 12:21:43 UTC  CROP  P25 P25_c01.jpg scan_box=575,1553,810,1634 size=700x241
2026-12-02 12:21:43 UTC  CROP  P27 P27_c01.jpg scan_box=572,1661,895,1750 size=700x193
2026-12-02 12:23:09 UTC  READINGS  places=23 letters=42 seen_sha256=1df9070b7bab290fee9e40da3391892dad06a04ee0d034193c1815952e080ae6
2026-12-02 12:24:33 UTC  CROP  P07 P07_c01.jpg scan_box=980,558,1086,611 size=700x350
2026-12-02 12:24:34 UTC  CROP  X02 X02_c01.jpg scan_box=902,1656,1096,1733 size=700x278 on=G03
2026-12-02 12:25:26 UTC  CROP  P12 P12_c02.jpg scan_box=735,928,850,993 size=700x396
2026-12-02 12:25:27 UTC  CROP  P25 P25_c02.jpg scan_box=794,1559,882,1620 size=700x485
2026-12-02 12:27:22 UTC  APPLY  places=23 changed=8 page_sha256=ee78c2fbde2c8b6529dbe4b59e4c0377abb7491efd7f5523fd79f7f2ea509295 answers_sha256=63707aba89c6a9b81a9dc6797b87c7d3df899b5788f17d22e56a5cc105d1de73 unknown_commands=0
2026-12-02 12:27:22 UTC  DONE  all conditions hold
2026-12-02 12:53:59 UTC  DONE  all conditions hold
```
