# How the run worked: Q87_07_87_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_07_87_038

Page: cote 87, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:54 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=20
2026-12-02 12:55:01 UTC  CROP  P01 P01_c01.jpg scan_box=167,45,285,120 size=700x445
2026-12-02 12:55:02 UTC  CROP  P04 P04_c01.jpg scan_box=633,332,755,403 size=700x407
2026-12-02 12:55:02 UTC  CROP  P06 P06_c01.jpg scan_box=206,659,363,745 size=700x383
2026-12-02 12:55:02 UTC  CROP  P07 P07_c01.jpg scan_box=394,600,916,719 size=700x160
2026-12-02 12:55:02 UTC  CROP  P08 P08_c01.jpg scan_box=663,608,728,671 size=700x678
2026-12-02 12:55:03 UTC  CROP  P09 P09_c01.jpg scan_box=643,768,844,862 size=700x327
2026-12-02 12:55:03 UTC  CROP  P11 P11_c01.jpg scan_box=392,1108,643,1190 size=700x229
2026-12-02 12:55:03 UTC  CROP  P12 P12_c01.jpg scan_box=1531,1106,1648,1201 size=700x568
2026-12-02 12:55:03 UTC  CROP  P13 P13_c01.jpg scan_box=1077,1399,1223,1470 size=700x340
2026-12-02 12:55:04 UTC  CROP  P15 P15_c01.jpg scan_box=1381,1493,1505,1564 size=700x401
2026-12-02 12:55:04 UTC  CROP  P17 P17_c01.jpg scan_box=1173,1895,1239,1968 size=633x700
2026-12-02 12:55:04 UTC  CROP  P19 P19_c01.jpg scan_box=1088,2100,1182,2175 size=700x559
2026-12-02 12:55:04 UTC  CROP  P21 P21_c01.jpg scan_box=38,2104,255,2321 size=700x700
2026-12-02 12:56:30 UTC  READINGS  places=14 letters=27 seen_sha256=b59ea8430106b578034152f063f457d8d38105a1330c2de45212b2782cf5f1c0
2026-12-02 12:58:22 UTC  CROP  P17 P17_c02.jpg scan_box=1515,636,1608,712 size=700x572 on=G02
2026-12-02 12:58:22 UTC  CROP  P05 P05_c01.jpg scan_box=625,474,962,558 size=700x174 on=G02
2026-12-02 12:58:22 UTC  CROP  X01 X01_c01.jpg scan_box=1576,2246,1683,2351 size=700x687 on=G06
2026-12-02 13:00:18 UTC  APPLY  places=14 changed=6 page_sha256=b3a08a12d19b74df927db62bfb6a96b271f9ae41b4f20132e5acf8346b01f1aa answers_sha256=3c48e7ef22c8ccda029f23aeed6da5e4e89577ae69c13f0be0f089822833cb3d unknown_commands=0
2026-12-02 13:00:18 UTC  DONE  all conditions hold
2026-12-02 13:30:08 UTC  DONE  all conditions hold
```
