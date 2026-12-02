# How the run worked: Q135_04_135_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_04_135_021

Page: cote 135, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:54:41 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 08:56:14 UTC  CROP  P01 P01_c01.jpg scan_box=457,175,619,229 size=700x233
2026-12-02 08:56:14 UTC  CROP  P03 P03_c01.jpg scan_box=419,316,523,372 size=700x377
2026-12-02 08:56:14 UTC  CROP  P04 P04_c01.jpg scan_box=1117,295,1303,396 size=700x380
2026-12-02 08:56:14 UTC  CROP  P07 P07_c01.jpg scan_box=1462,616,1654,682 size=700x241
2026-12-02 08:56:14 UTC  CROP  P08 P08_c01.jpg scan_box=797,642,1017,755 size=700x360
2026-12-02 08:56:14 UTC  CROP  P09 P09_c01.jpg scan_box=200,1079,351,1162 size=700x385 on=G03
2026-12-02 08:56:14 UTC  CROP  P10 P10_c01.jpg scan_box=330,1149,506,1218 size=700x274
2026-12-02 08:56:15 UTC  CROP  P11 P11_c01.jpg scan_box=596,1123,907,1215 size=700x207
2026-12-02 08:56:15 UTC  CROP  P13 P13_c01.jpg scan_box=706,1311,1143,1434 size=700x197
2026-12-02 08:56:15 UTC  CROP  P13 P13_c02.jpg scan_box=1136,1317,1575,1459 size=700x226
2026-12-02 08:56:15 UTC  CROP  P14 P14_c01.jpg scan_box=524,1417,1016,1547 size=700x185
2026-12-02 08:56:15 UTC  CROP  P14 P14_c02.jpg scan_box=592,1533,1400,1688 size=700x134
2026-12-02 08:56:15 UTC  CROP  P15 P15_c01.jpg scan_box=163,1705,755,1811 size=700x125
2026-12-02 08:56:16 UTC  CROP  P16 P16_c01.jpg scan_box=1069,1657,1531,1794 size=700x208
2026-12-02 08:56:16 UTC  CROP  P18 P18_c01.jpg scan_box=493,1814,608,1881 size=700x408
2026-12-02 08:57:20 UTC  READINGS  places=16 letters=32 seen_sha256=9e6a2253332648f7bf013166757acfdbef579cb1d912f62ebab7f963e41feb1e
2026-12-02 08:58:38 UTC  CROP  P14 P14_c03.jpg scan_box=853,1530,998,1596 size=700x319
2026-12-02 08:58:38 UTC  CROP  P22 P22_c01.jpg scan_box=71,418,311,782 size=462x700 on=page.jpg
2026-12-02 08:58:38 UTC  CROP  P23 P23_c01.jpg scan_box=1162,1376,1567,1470 size=700x162 on=G03
2026-12-02 08:59:52 UTC  APPLY  places=16 changed=3 page_sha256=26e005bf8d47a63abb37901eab8e13d92527bbfc28d973023417eece4936cab7 answers_sha256=b65ab206db7fa74c1efe48a2f24d193d745999edd7e3bd7317b1b71ad2a900e1 unknown_commands=0
2026-12-02 08:59:52 UTC  DONE  all conditions hold
2026-12-02 09:37:26 UTC  DONE  all conditions hold
```
