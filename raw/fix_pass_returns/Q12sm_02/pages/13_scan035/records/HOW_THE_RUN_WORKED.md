# How the run worked: Q12sm_02_13_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12sm_02_13_035

Page: cote 13, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:27 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=29
2026-12-02 15:55:04 UTC  CROP  P01 P01_c01.jpg scan_box=610,29,850,97 size=700x198
2026-12-02 15:55:05 UTC  CROP  X01 X01_c01.jpg scan_box=941,35,1171,120 size=700x259 on=G01
2026-12-02 15:55:05 UTC  CROP  P05 P05_c01.jpg scan_box=612,250,793,320 size=700x271
2026-12-02 15:55:05 UTC  CROP  P07 P07_c01.jpg scan_box=553,322,613,388 size=636x700
2026-12-02 15:55:05 UTC  CROP  P08 P08_c01.jpg scan_box=510,367,798,477 size=700x267
2026-12-02 15:55:05 UTC  CROP  P08 P08_c02.jpg scan_box=1002,373,1330,453 size=700x171
2026-12-02 15:55:05 UTC  CROP  P10 P10_c01.jpg scan_box=948,568,1116,693 size=700x521
2026-12-02 15:55:06 UTC  CROP  P15 P15_c01.jpg scan_box=535,1191,751,1293 size=700x331 on=G04
2026-12-02 15:55:06 UTC  CROP  P18 P18_c01.jpg scan_box=576,1427,924,1508 size=700x163 on=G04
2026-12-02 15:55:06 UTC  CROP  P19 P19_c01.jpg scan_box=509,1499,638,1570 size=700x385 on=G04
2026-12-02 15:55:06 UTC  CROP  P20 P20_c01.jpg scan_box=825,1450,1381,1539 size=700x112 on=G04
2026-12-02 15:55:06 UTC  CROP  P21 P21_c01.jpg scan_box=267,1503,981,1642 size=700x136 on=G04
2026-12-02 15:55:06 UTC  CROP  P22 P22_c01.jpg scan_box=283,1643,684,1734 size=700x159 on=G04
2026-12-02 15:55:06 UTC  CROP  P22 P22_c02.jpg scan_box=731,1574,1105,1681 size=700x200 on=G04
2026-12-02 15:55:07 UTC  CROP  P23 P23_c01.jpg scan_box=1532,1497,1652,1586 size=700x519 on=G04
2026-12-02 15:55:07 UTC  CROP  P24 P24_c01.jpg scan_box=739,1767,818,1832 size=700x576 on=G04
2026-12-02 15:55:07 UTC  CROP  P25 P25_c01.jpg scan_box=808,1744,938,1826 size=700x442 on=G04
2026-12-02 15:55:07 UTC  CROP  P29 P29_c01.jpg scan_box=678,525,1015,741 size=700x449 on=G02
2026-12-02 15:56:05 UTC  CROP  P01 P01_c02.jpg scan_box=722,27,838,93 size=700x398
2026-12-02 15:56:05 UTC  CROP  P08 P08_c03.jpg scan_box=520,399,592,469 size=700x681
2026-12-02 15:56:05 UTC  CROP  P25 P25_c02.jpg scan_box=913,1754,991,1818 size=700x574 on=G04
2026-12-02 15:57:05 UTC  READINGS  places=15 letters=17 seen_sha256=c6c19a952f11f02d728b8b4bb0d3efc2d9ab8c1b08fa0cae0d7c8d6af2e779e9
2026-12-02 16:00:13 UTC  APPLY  places=15 changed=10 page_sha256=3bcb9094d3a8043f8026f8b560f55b0c6fa2098ac4ff98765c0035fcce733767 answers_sha256=8d7f8d715d793bf7bd9af17cfb776aaa08812565d2a3a98713d56a08ddf61b50 unknown_commands=0
2026-12-02 16:00:13 UTC  DONE  all conditions hold
```
