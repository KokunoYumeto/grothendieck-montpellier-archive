# How the run worked: Q91_04_91_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_04_91_025

Page: cote 91, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:00 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 12:47:40 UTC  CROP  P01 P01_c01.jpg scan_box=416,68,729,225 size=700x351
2026-12-02 12:47:41 UTC  CROP  P01 P01_c02.jpg scan_box=647,243,887,329 size=700x251
2026-12-02 12:47:41 UTC  CROP  P03 P03_c01.jpg scan_box=328,665,444,754 size=700x537
2026-12-02 12:47:41 UTC  CROP  P04 P04_c01.jpg scan_box=1054,831,1152,929 size=700x700
2026-12-02 12:47:41 UTC  CROP  P05 P05_c01.jpg scan_box=1322,904,1438,1004 size=700x603
2026-12-02 12:47:42 UTC  CROP  P06 P06_c01.jpg scan_box=344,1153,430,1248 size=634x700
2026-12-02 12:47:42 UTC  CROP  P07 P07_c01.jpg scan_box=518,1149,604,1224 size=700x610
2026-12-02 12:47:42 UTC  CROP  P08 P08_c01.jpg scan_box=330,1433,602,1544 size=700x286
2026-12-02 12:47:42 UTC  CROP  P11 P11_c01.jpg scan_box=1239,1556,1678,1646 size=700x144
2026-12-02 12:47:43 UTC  CROP  P12 P12_c01.jpg scan_box=976,1632,1533,1772 size=700x176
2026-12-02 12:47:43 UTC  CROP  P14 P14_c01.jpg scan_box=1397,310,1682,529 size=700x538 on=G02
2026-12-02 12:47:43 UTC  CROP  P14 P14_c02.jpg scan_box=1065,213,1256,322 size=700x399 on=G01
2026-12-02 12:47:43 UTC  CROP  P16 P16_c01.jpg scan_box=1050,2022,1582,2102 size=700x105 on=G04
2026-12-02 12:47:44 UTC  CROP  P17 P17_c01.jpg scan_box=50,2065,166,2158 size=700x561 on=page.jpg
2026-12-02 12:48:50 UTC  READINGS  places=12 letters=23 seen_sha256=adbae03db22fe4babd940857cdf3aa33ad31580647b5393bc0c62e0a3518d1e9
2026-12-02 12:50:17 UTC  CROP  P01 P01_c03.jpg scan_box=690,177,733,238 size=493x700
2026-12-02 12:50:17 UTC  CROP  X01 X01_c01.jpg scan_box=1199,1707,1481,1824 size=700x290 on=G04
2026-12-02 12:52:29 UTC  APPLY-STOPPED  row P01: decided_by is ''; write one of STROKE, HIS, PAGE, INK, SKELETON, SENSE, PLAIN (PAGE with its band, e.g. PAGE B03).
2026-12-02 12:52:58 UTC  APPLY  places=12 changed=7 page_sha256=d1a9172435ffd96ea8cd09b1fa93fe9390ef0cf773ed1b4a5f5146e4c6a773a3 answers_sha256=3240ef1308c8c62b31cf059d93a48484d673bbe4a82348dfe6d5c4578acf33b3 unknown_commands=0
2026-12-02 12:52:58 UTC  DONE  all conditions hold
2026-12-02 13:20:36 UTC  APPLY  places=12 changed=8 page_sha256=721c8026c23f9c27657e2779ae4649432af2b52340ab07be6a3232abaeb09965 answers_sha256=ab78b2fb2d2d2df6ece93c3af7bb5ea72344f89a750a3969a3ce97d18d465494 unknown_commands=0
2026-12-02 13:20:36 UTC  DONE  all conditions hold
2026-12-02 13:30:36 UTC  DONE  all conditions hold
```
