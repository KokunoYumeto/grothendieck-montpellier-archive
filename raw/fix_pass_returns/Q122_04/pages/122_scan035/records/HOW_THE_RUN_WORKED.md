# How the run worked: Q122_04_122_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_04_122_035

Page: cote 122, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: X01 (none (G01 x0.88)).

## The log

```
2026-12-02 12:54:20 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=18
2026-12-02 12:56:41 UTC  CROP  P01 P01_c01.jpg scan_box=240,206,350,278 size=700x458
2026-12-02 12:56:42 UTC  CROP  P01 P01_c02.jpg scan_box=348,206,577,301 size=700x290
2026-12-02 12:56:42 UTC  CROP  P02 P02_c01.jpg scan_box=903,203,987,281 size=700x650
2026-12-02 12:56:42 UTC  CROP  P03 P03_c01.jpg scan_box=1507,219,1581,302 size=624x700
2026-12-02 12:56:42 UTC  CROP  P04 P04_c01.jpg scan_box=771,384,839,464 size=595x700
2026-12-02 12:56:43 UTC  CROP  P05 P05_c01.jpg scan_box=979,380,1149,459 size=700x325
2026-12-02 12:56:43 UTC  CROP  P06 P06_c01.jpg scan_box=1330,381,1442,453 size=700x450
2026-12-02 12:56:43 UTC  CROP  P07 P07_c01.jpg scan_box=916,474,1175,585 size=700x300
2026-12-02 12:56:44 UTC  CROP  P08 P08_c01.jpg scan_box=1350,478,1651,568 size=700x209
2026-12-02 12:56:44 UTC  CROP  P09 P09_c01.jpg scan_box=393,585,620,703 size=700x364
2026-12-02 12:56:44 UTC  CROP  P10 P10_c01.jpg scan_box=604,704,910,787 size=700x190
2026-12-02 12:56:44 UTC  CROP  P11 P11_c01.jpg scan_box=1028,674,1259,763 size=700x270
2026-12-02 12:56:45 UTC  CROP  P12 P12_c01.jpg scan_box=281,812,568,904 size=700x224
2026-12-02 12:56:45 UTC  CROP  P13 P13_c01.jpg scan_box=805,792,878,868 size=672x700
2026-12-02 12:56:45 UTC  CROP  P14 P14_c01.jpg scan_box=1160,758,1355,847 size=700x319
2026-12-02 12:56:46 UTC  CROP  P15 P15_c01.jpg scan_box=1530,716,1675,816 size=700x483 on=page.jpg
2026-12-02 12:56:46 UTC  CROP  P16 P16_c01.jpg scan_box=732,896,1056,961 size=700x140
2026-12-02 12:56:46 UTC  CROP  P17 P17_c01.jpg scan_box=651,1000,899,1074 size=700x209
2026-12-02 12:56:46 UTC  CROP  P18 P18_c01.jpg scan_box=889,1380,1288,1521 size=700x247
2026-12-02 12:59:04 UTC  CROP  P12 P12_c02.jpg scan_box=475,814,537,881 size=648x700
2026-12-02 12:59:04 UTC  CROP  P15 P15_c02.jpg scan_box=700,720,748,748 size=700x408
2026-12-02 12:59:11 UTC  CROP  P15 P15_c03.jpg scan_box=1515,796,1679,892 size=700x410 on=page.jpg
2026-12-02 13:00:12 UTC  READINGS  places=18 letters=35 seen_sha256=acfba6d4417a796d5fbfa136a48b91961e3a96ad512c54dd9ca76f139833269f
2026-12-02 13:07:02 UTC  APPLY  places=18 changed=11 page_sha256=047c06e8f7d4e0bbde30c2d0f31b58dfa85a2065c0b5a59e7b85bd42c12c339c answers_sha256=18865fbdd956f1820b7d0174a7f1de99d8baaf6845915e43eb60d3292ee6c33f unknown_commands=0
2026-12-02 13:07:02 UTC  DONE  all conditions hold
2026-12-02 13:08:14 UTC  DONE  all conditions hold
```
