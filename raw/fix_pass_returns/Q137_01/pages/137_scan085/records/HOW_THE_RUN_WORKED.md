# How the run worked: Q137_01_137_085

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_01_137_085

Page: cote 137, scan 85. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P21 (none (G04 x1.00)).

## The log

```
2026-12-02 08:43:31 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=23
2026-12-02 08:44:30 UTC  CROP  P01 P01_c01.jpg scan_box=170,187,439,277 size=700x234
2026-12-02 08:44:30 UTC  CROP  P01 P01_c02.jpg scan_box=402,187,680,286 size=700x249
2026-12-02 08:44:30 UTC  CROP  P03 P03_c01.jpg scan_box=961,165,1178,264 size=700x319
2026-12-02 08:44:30 UTC  CROP  P04 P04_c01.jpg scan_box=1026,278,1300,390 size=700x286
2026-12-02 08:44:30 UTC  CROP  P07 P07_c01.jpg scan_box=519,640,863,728 size=700x179 on=page.jpg
2026-12-02 08:44:31 UTC  CROP  P08 P08_c01.jpg scan_box=336,945,442,1010 size=700x429
2026-12-02 08:44:31 UTC  CROP  P09 P09_c01.jpg scan_box=582,926,698,1000 size=700x447
2026-12-02 08:44:31 UTC  CROP  P10 P10_c01.jpg scan_box=697,930,947,996 size=700x185
2026-12-02 08:44:31 UTC  CROP  P11 P11_c01.jpg scan_box=160,1113,519,1182 size=700x135
2026-12-02 08:44:31 UTC  CROP  P12 P12_c01.jpg scan_box=646,1110,743,1173 size=700x455
2026-12-02 08:44:31 UTC  CROP  P14 P14_c01.jpg scan_box=870,1171,1354,1255 size=700x121
2026-12-02 08:44:32 UTC  CROP  P15 P15_c01.jpg scan_box=196,1286,612,1396 size=700x185
2026-12-02 08:44:32 UTC  CROP  P16 P16_c01.jpg scan_box=783,1258,1065,1330 size=700x179
2026-12-02 08:44:32 UTC  CROP  P17 P17_c01.jpg scan_box=229,1398,522,1494 size=700x229
2026-12-02 08:44:32 UTC  CROP  P20 P20_c01.jpg scan_box=874,1702,1224,1815 size=700x226
2026-12-02 08:44:32 UTC  CROP  P22 P22_c01.jpg scan_box=1019,1923,1088,1983 size=700x609
2026-12-02 08:44:32 UTC  CROP  P23 P23_c01.jpg scan_box=516,1995,885,2113 size=700x224
2026-12-02 08:44:33 UTC  CROP  P23 P23_c02.jpg scan_box=885,1983,1185,2094 size=700x259
2026-12-02 08:44:33 UTC  CROP  P25 P25_c01.jpg scan_box=18,2108,212,2225 size=700x422
2026-12-02 08:51:34 UTC  READINGS  places=20 letters=34 seen_sha256=27b44b27c16a372f6b49d64d36a98af75eff16fcf68b32c86e6cbb8ff040c610
2026-12-02 08:52:38 UTC  CROP  P02 P02_c01.jpg scan_box=805,199,931,260 size=700x339
2026-12-02 08:52:38 UTC  CROP  P25 P25_c02.jpg scan_box=1374,1273,1481,1468 size=384x700 on=page.jpg
2026-12-02 08:52:38 UTC  CROP  X01 X01_c01.jpg scan_box=876,1701,1231,1816 size=700x227 on=G04
2026-12-02 08:52:39 UTC  CROP  X02 X02_c01.jpg scan_box=155,1025,430,1106 size=700x206 on=G02
2026-12-02 09:05:02 UTC  APPLY  places=20 changed=13 page_sha256=664f295d0bae24802480e5738db74598f5c4226557a5aeceb4339d1e56509cf4 answers_sha256=91fc800b1733e22b2436f7d9af7cc0afedc4e50e3eb961087ffc2c89dbb978fe unknown_commands=0
2026-12-02 09:05:02 UTC  DONE  all conditions hold
2026-12-02 09:05:45 UTC  DONE  all conditions hold
```
