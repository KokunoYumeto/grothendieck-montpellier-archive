# How the run worked: Q122_02_122_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_02_122_022

Page: cote 122, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: P10 (none (G03 x1.00)).

## The log

```
2026-12-02 12:45:29 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=22
2026-12-02 12:47:57 UTC  CROP  P01 P01_c01.jpg scan_box=954,42,1191,118 size=700x224
2026-12-02 12:47:58 UTC  CROP  P01 P01_c02.jpg scan_box=591,115,883,290 size=700x420
2026-12-02 12:47:58 UTC  CROP  P02 P02_c01.jpg scan_box=1333,335,1686,422 size=700x173
2026-12-02 12:47:58 UTC  CROP  P03 P03_c01.jpg scan_box=452,411,656,506 size=700x326
2026-12-02 12:47:58 UTC  CROP  P05 P05_c01.jpg scan_box=964,516,1210,636 size=700x341
2026-12-02 12:47:58 UTC  CROP  P07 P07_c01.jpg scan_box=640,693,819,765 size=700x282
2026-12-02 12:47:59 UTC  CROP  P08 P08_c01.jpg scan_box=1015,669,1426,794 size=700x213
2026-12-02 12:47:59 UTC  CROP  P09 P09_c01.jpg scan_box=502,802,665,872 size=700x301
2026-12-02 12:47:59 UTC  CROP  P09 P09_c02.jpg scan_box=706,803,921,868 size=700x212
2026-12-02 12:48:00 UTC  CROP  P12 P12_c01.jpg scan_box=313,967,545,1040 size=700x220
2026-12-02 12:48:01 UTC  CROP  P12 P12_c02.jpg scan_box=543,965,857,1042 size=700x172
2026-12-02 12:48:01 UTC  CROP  P13 P13_c01.jpg scan_box=852,958,959,1027 size=700x451
2026-12-02 12:48:02 UTC  CROP  P14 P14_c01.jpg scan_box=963,962,1099,1029 size=700x345
2026-12-02 12:48:02 UTC  CROP  P15 P15_c01.jpg scan_box=500,1313,785,1414 size=700x248
2026-12-02 12:48:03 UTC  CROP  P15 P15_c02.jpg scan_box=993,1311,1349,1459 size=700x291
2026-12-02 12:48:03 UTC  CROP  P16 P16_c01.jpg scan_box=859,1466,1088,1543 size=700x235
2026-12-02 12:48:03 UTC  CROP  P17 P17_c01.jpg scan_box=610,1582,953,1664 size=700x167
2026-12-02 12:48:04 UTC  CROP  P18 P18_c01.jpg scan_box=575,1730,880,1837 size=700x246
2026-12-02 12:48:04 UTC  CROP  P18 P18_c02.jpg scan_box=863,1703,1115,1807 size=700x289
2026-12-02 12:48:05 UTC  CROP  P20 P20_c01.jpg scan_box=720,1875,1073,2038 size=700x323
2026-12-02 12:48:05 UTC  CROP  P20 P20_c02.jpg scan_box=591,2017,961,2112 size=700x180
2026-12-02 12:48:06 UTC  CROP  P23 P23_c01.jpg scan_box=1349,140,1597,249 size=700x308 on=G01
2026-12-02 12:48:06 UTC  CROP  P24 P24_c01.jpg scan_box=11,691,338,1120 size=534x700 on=page.jpg
2026-12-02 12:48:07 UTC  CROP  P25 P25_c01.jpg scan_box=1321,1894,1708,2138 size=700x441 on=G05
2026-12-02 12:49:36 UTC  CROP  P17 P17_c02.jpg scan_box=1328,1580,1671,1670 size=700x184
2026-12-02 12:49:37 UTC  CROP  P19 P19_c01.jpg scan_box=1052,1810,1175,1891 size=700x461 on=G05
2026-12-02 12:51:28 UTC  READINGS  places=21 letters=42 seen_sha256=6cf56a997c4eef8a049bf678e7b4746ea331b1f26936d444ae2872b0ac8b38b4
2026-12-02 12:52:40 UTC  CROP  X01 X01_c01.jpg scan_box=988,1475,1081,1543 size=700x512 on=G04
2026-12-02 12:52:40 UTC  CROP  P24 P24_c02.jpg scan_box=24,879,332,1120 size=700x548 on=G03
2026-12-02 12:59:20 UTC  APPLY  places=21 changed=11 page_sha256=1115fd81fb8ff5e70cfe5c8c5225797fd3c2ed55809286e6edea6915c3afb983 answers_sha256=0eeb45b4c4632c4c12d290520d05b773184a0cfb070f247134b532c43105d089 unknown_commands=0
2026-12-02 12:59:21 UTC  DONE  all conditions hold
2026-12-02 13:00:59 UTC  DONE  all conditions hold
2026-12-02 13:02:05 UTC  DONE  all conditions hold
```
