# How the run worked: Q40_01_40_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_01_40_006

Page: cote 40, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:11 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=18
2026-12-02 12:52:50 UTC  CROP  P01 P01_c01.jpg scan_box=589,175,1074,293 size=700x170
2026-12-02 12:52:50 UTC  CROP  P02 P02_c01.jpg scan_box=1014,411,1206,521 size=700x401
2026-12-02 12:52:51 UTC  CROP  P03 P03_c01.jpg scan_box=271,542,730,621 size=700x120
2026-12-02 12:52:51 UTC  CROP  P04 P04_c01.jpg scan_box=923,612,1439,737 size=700x170 on=G01
2026-12-02 12:52:51 UTC  CROP  P05 P05_c01.jpg scan_box=924,712,1373,792 size=700x125
2026-12-02 12:52:51 UTC  CROP  P06 P06_c01.jpg scan_box=594,789,740,876 size=700x417
2026-12-02 12:52:51 UTC  CROP  P06 P06_c02.jpg scan_box=1100,783,1289,860 size=700x285
2026-12-02 12:52:52 UTC  CROP  P07 P07_c01.jpg scan_box=1086,888,1453,984 size=700x183
2026-12-02 12:52:52 UTC  CROP  P08 P08_c01.jpg scan_box=677,1078,759,1140 size=700x529
2026-12-02 12:52:52 UTC  CROP  P09 P09_c01.jpg scan_box=1263,1064,1569,1145 size=700x185
2026-12-02 12:52:52 UTC  CROP  P10 P10_c01.jpg scan_box=1224,1107,1726,1261 size=700x215
2026-12-02 12:52:53 UTC  CROP  P11 P11_c01.jpg scan_box=816,1331,1320,1465 size=700x186
2026-12-02 12:52:53 UTC  CROP  P11 P11_c02.jpg scan_box=459,1491,798,1674 size=700x378
2026-12-02 12:52:53 UTC  CROP  P12 P12_c01.jpg scan_box=650,1599,889,1689 size=700x264
2026-12-02 12:52:53 UTC  CROP  P13 P13_c01.jpg scan_box=489,1736,656,1807 size=700x298
2026-12-02 12:52:54 UTC  CROP  P15 P15_c01.jpg scan_box=744,1807,811,1902 size=494x700
2026-12-02 12:52:54 UTC  CROP  P16 P16_c01.jpg scan_box=1575,1772,1691,1850 size=700x471
2026-12-02 12:52:54 UTC  CROP  P18 P18_c01.jpg scan_box=1030,2100,1530,2190 size=700x126
2026-12-02 12:54:20 UTC  READINGS  places=16 letters=30 seen_sha256=33e6100fc4a4a9cec94e82b2c12c3aabae19fa2a7d1408287b6bd668facd3716
2026-12-02 12:56:08 UTC  CROP  P18 P18_c02.jpg scan_box=790,2089,1162,2191 size=700x192
2026-12-02 12:56:09 UTC  CROP  X01 X01_c01.jpg scan_box=469,1136,802,1269 size=700x280 on=G03
2026-12-02 12:58:43 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:59:46 UTC  APPLY  places=16 changed=4 page_sha256=6ecbd78a9349858adf8d39f0b71aad4b2f21e00c5ccb321e22ebbe5f50d06be2 answers_sha256=440f94aaa0a9421e69230dd8c385bee3c517a3584a40c5dee4751ba78320d26f unknown_commands=0
2026-12-02 12:59:46 UTC  DONE  all conditions hold
2026-12-02 13:01:21 UTC  APPLY  places=16 changed=4 page_sha256=6ecbd78a9349858adf8d39f0b71aad4b2f21e00c5ccb321e22ebbe5f50d06be2 answers_sha256=ae095823f308147997e7eb93ac58e44d99ea2e73d9e345bf7aad71398ceb12c4 unknown_commands=0
2026-12-02 13:01:21 UTC  DONE  all conditions hold
2026-12-02 13:01:57 UTC  DONE  all conditions hold
```
