# How the run worked: Q55_03_55_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_03_55_015

Page: cote 55, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:43 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=34
2026-12-02 11:43:22 UTC  CROP  P01 P01_c01.jpg scan_box=292,124,593,208 size=700x195
2026-12-02 11:43:22 UTC  CROP  P02 P02_c01.jpg scan_box=1054,123,1681,208 size=700x95
2026-12-02 11:43:23 UTC  CROP  P03 P03_c01.jpg scan_box=1524,256,1701,322 size=700x261
2026-12-02 11:43:23 UTC  CROP  P04 P04_c01.jpg scan_box=290,391,738,451 size=700x94
2026-12-02 11:43:23 UTC  CROP  P05 P05_c01.jpg scan_box=1006,392,1256,454 size=700x174
2026-12-02 11:43:24 UTC  CROP  P09 P09_c01.jpg scan_box=1618,532,1698,591 size=700x516
2026-12-02 11:43:24 UTC  CROP  P10 P10_c01.jpg scan_box=925,614,1533,716 size=700x117
2026-12-02 11:43:24 UTC  CROP  P12 P12_c01.jpg scan_box=369,847,984,920 size=700x83
2026-12-02 11:43:24 UTC  CROP  P16 P16_c01.jpg scan_box=1573,923,1681,987 size=700x415
2026-12-02 11:43:25 UTC  CROP  P17 P17_c01.jpg scan_box=690,989,1182,1056 size=700x95
2026-12-02 11:43:25 UTC  CROP  P18 P18_c01.jpg scan_box=60,1027,401,1238 size=700x433
2026-12-02 11:43:25 UTC  CROP  P21 P21_c01.jpg scan_box=1251,1126,1354,1183 size=700x387
2026-12-02 11:43:25 UTC  CROP  P22 P22_c01.jpg scan_box=671,1180,1332,1248 size=700x72
2026-12-02 11:43:25 UTC  CROP  P23 P23_c01.jpg scan_box=1510,1395,1645,1448 size=700x275
2026-12-02 11:43:26 UTC  CROP  P24 P24_c01.jpg scan_box=331,1431,719,1513 size=700x148
2026-12-02 11:43:26 UTC  CROP  P27 P27_c01.jpg scan_box=1525,1596,1680,1647 size=700x230
2026-12-02 11:43:26 UTC  CROP  P29 P29_c01.jpg scan_box=729,1793,1264,1872 size=700x103
2026-12-02 11:43:26 UTC  CROP  P30 P30_c01.jpg scan_box=859,1849,937,1933 size=650x700
2026-12-02 11:43:27 UTC  CROP  P31 P31_c01.jpg scan_box=1005,1863,1084,1923 size=700x532
2026-12-02 11:43:27 UTC  CROP  P32 P32_c01.jpg scan_box=1637,1933,1707,1998 size=700x650
2026-12-02 11:43:27 UTC  CROP  P33 P33_c01.jpg scan_box=1044,2009,1151,2065 size=700x366
2026-12-02 11:43:27 UTC  CROP  P34 P34_c01.jpg scan_box=1186,2012,1297,2075 size=700x397
2026-12-02 11:43:27 UTC  CROP  P35 P35_c01.jpg scan_box=17,1231,340,1725 size=458x700 on=G04
2026-12-02 11:45:25 UTC  CROP  P35 P35_c02.jpg scan_box=38,1497,323,1720 size=700x548 on=G04
2026-12-02 11:45:25 UTC  CROP  P10 P10_c02.jpg scan_box=51,702,296,878 size=700x503 on=G02
2026-12-02 11:45:26 UTC  CROP  X01 X01_c01.jpg scan_box=1640,454,1703,521 size=658x700 on=G01
2026-12-02 11:46:12 UTC  READINGS  places=23 letters=45 seen_sha256=1de72fed1d6574b65ca7eff3b66ede7ba95242ccb2f33f75f2a74a546f6d7482
2026-12-02 11:48:33 UTC  CROP  P35 P35_c03.jpg scan_box=19,1334,104,1407 size=700x601 on=G04
2026-12-02 11:48:33 UTC  CROP  X02 X02_c01.jpg scan_box=802,1263,1018,1319 size=700x181 on=G04
2026-12-02 11:50:42 UTC  APPLY  places=23 changed=9 page_sha256=52bee2a1027f3bf896e99c5c11e802b26e84a9659037ee5fa2b96c24cd3f2686 answers_sha256=c418c1ac071b4ab5c678575e9abeeeb6adfbaa876e07d3e1b6241be66168f4b6 unknown_commands=0
2026-12-02 11:50:42 UTC  DONE  all conditions hold
2026-12-02 12:04:11 UTC  DONE  all conditions hold
```
