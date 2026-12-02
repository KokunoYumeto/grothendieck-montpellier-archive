# How the run worked: Q67_01_67_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_01_67_007

Page: cote 67, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:53:12 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=17
2026-12-02 09:55:20 UTC  CROP  P01 P01_c01.jpg scan_box=1364,62,1553,127 size=700x241
2026-12-02 09:55:20 UTC  CROP  P03 P03_c01.jpg scan_box=949,255,1155,325 size=700x238
2026-12-02 09:55:20 UTC  CROP  P04 P04_c01.jpg scan_box=528,337,638,402 size=700x414
2026-12-02 09:55:20 UTC  CROP  P05 P05_c01.jpg scan_box=257,458,581,528 size=700x151
2026-12-02 09:55:21 UTC  CROP  P06 P06_c01.jpg scan_box=1139,442,1538,535 size=700x163
2026-12-02 09:55:21 UTC  CROP  P07 P07_c01.jpg scan_box=612,535,1099,624 size=700x128
2026-12-02 09:55:21 UTC  CROP  P08 P08_c01.jpg scan_box=654,597,856,693 size=700x333
2026-12-02 09:55:21 UTC  CROP  P09 P09_c01.jpg scan_box=862,618,1188,824 size=700x442
2026-12-02 09:55:21 UTC  CROP  P09 P09_c02.jpg scan_box=1172,608,1655,729 size=700x175
2026-12-02 09:55:22 UTC  CROP  P10 P10_c01.jpg scan_box=1201,814,1613,980 size=700x282
2026-12-02 09:55:22 UTC  CROP  P11 P11_c01.jpg scan_box=610,956,859,1042 size=700x242
2026-12-02 09:55:22 UTC  CROP  P12 P12_c01.jpg scan_box=910,1029,1402,1154 size=700x178
2026-12-02 09:55:22 UTC  CROP  P12 P12_c02.jpg scan_box=1289,1025,1654,1190 size=700x316
2026-12-02 09:55:22 UTC  CROP  P14 P14_c01.jpg scan_box=951,1271,1274,1406 size=700x293
2026-12-02 09:55:22 UTC  CROP  P14 P14_c02.jpg scan_box=1289,1350,1545,1428 size=700x213
2026-12-02 09:55:23 UTC  CROP  P15 P15_c01.jpg scan_box=1113,1548,1649,1724 size=700x230
2026-12-02 09:55:23 UTC  CROP  P15 P15_c02.jpg scan_box=921,1397,1569,1547 size=700x162
2026-12-02 09:55:23 UTC  CROP  P16 P16_c01.jpg scan_box=578,1717,1169,1942 size=700x266
2026-12-02 09:55:23 UTC  CROP  P16 P16_c02.jpg scan_box=1193,1694,1642,1947 size=700x394
2026-12-02 09:55:23 UTC  CROP  P17 P17_c01.jpg scan_box=496,1985,999,2160 size=700x244
2026-12-02 09:55:23 UTC  CROP  P17 P17_c02.jpg scan_box=484,2153,802,2237 size=700x185
2026-12-02 09:55:23 UTC  CROP  P18 P18_c01.jpg scan_box=49,1017,452,1206 size=700x328 on=G04
2026-12-02 09:58:07 UTC  READINGS  places=17 letters=33 seen_sha256=513e1dcfe0113dea58e33d09a053d11bbc2542fb3f09c589953c40454cbe3aff
2026-12-02 09:59:45 UTC  CROP  P14 P14_c03.jpg scan_box=1413,1270,1606,1370 size=700x363
2026-12-02 09:59:45 UTC  CROP  P16 P16_c03.jpg scan_box=269,1705,560,1830 size=700x301
2026-12-02 09:59:45 UTC  CROP  P09 P09_c03.jpg scan_box=659,604,889,702 size=700x298
2026-12-02 10:02:41 UTC  APPLY  places=17 changed=11 page_sha256=522baf642e2d97030b76743ee62599cdd66eb02656a081d4fc7368a3cd6ad485 answers_sha256=a1be1799f5235011043fe7e180f6aec5e9fc4115cc6bf932b7d73f0a5a5af1b4 unknown_commands=0
2026-12-02 10:02:41 UTC  DONE  all conditions hold
2026-12-02 10:05:18 UTC  DONE  all conditions hold
2026-12-02 10:07:15 UTC  DONE  all conditions hold
```
