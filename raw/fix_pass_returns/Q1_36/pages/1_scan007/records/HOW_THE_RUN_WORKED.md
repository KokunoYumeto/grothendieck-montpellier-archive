# How the run worked: Q1_36_1_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_36_1_007

Page: cote 1, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 7 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:46 UTC  PLACES  places=19 pictures=6 his=3 placed_by_map=31
2026-12-02 09:26:32 UTC  CROP  P01 P01_c01.jpg scan_box=697,357,783,422 size=700x529
2026-12-02 09:26:32 UTC  CROP  P06 P06_c01.jpg scan_box=757,841,1007,949 size=700x302
2026-12-02 09:26:33 UTC  CROP  P06 P06_c02.jpg scan_box=1382,853,1666,943 size=700x222
2026-12-02 09:26:33 UTC  CROP  P07 P07_c01.jpg scan_box=1630,968,1741,1046 size=700x492
2026-12-02 09:26:33 UTC  CROP  P12 P12_c01.jpg scan_box=1501,1139,1621,1199 size=700x350
2026-12-02 09:26:33 UTC  CROP  P13 P13_c01.jpg scan_box=630,1202,720,1278 size=700x591
2026-12-02 09:26:33 UTC  CROP  P16 P16_c01.jpg scan_box=935,1470,1098,1567 size=700x417
2026-12-02 09:26:33 UTC  CROP  P19 P19_c01.jpg scan_box=847,1665,1199,1749 size=700x167
2026-12-02 09:26:34 UTC  CROP  P19 P19_c02.jpg scan_box=916,1739,1293,1809 size=700x130
2026-12-02 09:26:34 UTC  CROP  P20 P20_c01.jpg scan_box=539,1810,608,1888 size=619x700
2026-12-02 09:26:34 UTC  CROP  P22 P22_c01.jpg scan_box=622,1978,713,2048 size=700x538
2026-12-02 09:26:34 UTC  CROP  P25 P25_c01.jpg scan_box=508,2136,559,2192 size=638x700
2026-12-02 09:26:34 UTC  CROP  P27 P27_c01.jpg scan_box=1049,2128,1317,2211 size=700x217
2026-12-02 09:26:34 UTC  CROP  P28 P28_c01.jpg scan_box=528,2172,716,2260 size=700x328
2026-12-02 09:26:34 UTC  CROP  P29 P29_c01.jpg scan_box=1459,2200,1682,2276 size=700x239
2026-12-02 09:26:35 UTC  CROP  P30 P30_c01.jpg scan_box=882,2288,1291,2361 size=700x125
2026-12-02 09:26:35 UTC  CROP  P31 P31_c01.jpg scan_box=783,2459,1027,2552 size=700x267
2026-12-02 09:26:35 UTC  CROP  P31 P31_c02.jpg scan_box=1146,2486,1431,2559 size=700x179
2026-12-02 09:26:35 UTC  CROP  P32 P32_c01.jpg scan_box=17,38,265,257 size=700x618 on=page.jpg
2026-12-02 09:26:35 UTC  CROP  P32 P32_c02.jpg scan_box=17,235,210,509 size=493x700 on=page.jpg
2026-12-02 09:28:17 UTC  READINGS  places=19 letters=38 seen_sha256=dced5fa531aa7408586398ddc5363a6fc60e2e973b37a595ac7edadeb4360b84
2026-12-02 09:30:24 UTC  CROP  P30 P30_c02.jpg scan_box=1132,2292,1504,2364 size=700x135
2026-12-02 09:30:24 UTC  CROP  X01 X01_c01.jpg scan_box=17,1775,270,1942 size=700x462 on=page.jpg
2026-12-02 09:31:33 UTC  CROP  X02 X02_c01.jpg scan_box=1474,2196,1688,2270 size=700x242 on=G05
2026-12-02 09:33:35 UTC  APPLY  places=19 changed=5 page_sha256=fcf1fded4ba42f1fee7df920a7f01cdf2ed8e120ffd8ae76b025cf272f2684bf answers_sha256=391fa4c88bab5e9c9fdaef4d482d66ce74e98c6b28145f2000c3eb6155d362c5 unknown_commands=0
2026-12-02 09:33:35 UTC  DONE  all conditions hold
2026-12-02 09:34:19 UTC  DONE  all conditions hold
```
