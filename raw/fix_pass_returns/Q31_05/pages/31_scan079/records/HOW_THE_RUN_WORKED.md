# How the run worked: Q31_05_31_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_05_31_079

Page: cote 31, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:02 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=25
2026-12-02 08:31:56 UTC  CROP  P01 P01_c01.jpg scan_box=296,111,636,333 size=700x457
2026-12-02 08:31:56 UTC  CROP  P02 P02_c01.jpg scan_box=979,152,1217,238 size=700x253
2026-12-02 08:31:56 UTC  CROP  P03 P03_c01.jpg scan_box=1418,177,1544,247 size=700x389
2026-12-02 08:31:56 UTC  CROP  P04 P04_c01.jpg scan_box=822,246,931,310 size=700x411
2026-12-02 08:31:57 UTC  CROP  P05 P05_c01.jpg scan_box=1311,232,1619,321 size=700x202
2026-12-02 08:31:57 UTC  CROP  P06 P06_c01.jpg scan_box=829,332,1212,433 size=700x185
2026-12-02 08:31:57 UTC  CROP  P07 P07_c01.jpg scan_box=1168,424,1506,515 size=700x188
2026-12-02 08:31:57 UTC  CROP  P08 P08_c01.jpg scan_box=850,486,965,548 size=700x377
2026-12-02 08:31:57 UTC  CROP  P09 P09_c01.jpg scan_box=1131,516,1660,640 size=700x164
2026-12-02 08:31:57 UTC  CROP  P10 P10_c01.jpg scan_box=372,606,845,715 size=700x161
2026-12-02 08:31:57 UTC  CROP  P10 P10_c02.jpg scan_box=838,611,1145,704 size=700x212
2026-12-02 08:31:58 UTC  CROP  P11 P11_c01.jpg scan_box=491,927,882,1047 size=700x215
2026-12-02 08:31:58 UTC  CROP  P12 P12_c01.jpg scan_box=1565,945,1665,1034 size=700x623
2026-12-02 08:31:58 UTC  CROP  P13 P13_c01.jpg scan_box=535,1071,692,1166 size=700x424
2026-12-02 08:31:58 UTC  CROP  P14 P14_c01.jpg scan_box=1244,1071,1460,1140 size=700x224
2026-12-02 08:31:58 UTC  CROP  P15 P15_c01.jpg scan_box=339,1277,689,1375 size=700x196
2026-12-02 08:31:58 UTC  CROP  P16 P16_c01.jpg scan_box=646,1469,1013,1581 size=700x214
2026-12-02 08:31:59 UTC  CROP  P16 P16_c02.jpg scan_box=1012,1439,1377,1583 size=700x276
2026-12-02 08:31:59 UTC  CROP  P17 P17_c01.jpg scan_box=474,1619,785,1705 size=700x194
2026-12-02 08:31:59 UTC  CROP  P19 P19_c01.jpg scan_box=1347,1567,1642,1692 size=700x297
2026-12-02 08:31:59 UTC  CROP  P20 P20_c01.jpg scan_box=1028,1707,1152,1777 size=700x395
2026-12-02 08:31:59 UTC  CROP  P21 P21_c01.jpg scan_box=371,1809,587,1895 size=700x279
2026-12-02 08:31:59 UTC  CROP  P23 P23_c01.jpg scan_box=749,1889,846,1963 size=700x534
2026-12-02 08:31:59 UTC  CROP  P24 P24_c01.jpg scan_box=894,1896,973,1967 size=700x629
2026-12-02 08:32:00 UTC  CROP  P25 P25_c01.jpg scan_box=1065,1961,1270,2024 size=700x215
2026-12-02 08:32:00 UTC  CROP  P26 P26_c01.jpg scan_box=380,2041,554,2138 size=700x390
2026-12-02 08:33:12 UTC  CROP  P07 P07_c02.jpg scan_box=937,410,1149,510 size=700x330
2026-12-02 08:33:12 UTC  CROP  P10 P10_c03.jpg scan_box=519,555,1018,614 size=700x83
2026-12-02 08:33:12 UTC  CROP  P24 P24_c02.jpg scan_box=1006,1889,1139,1949 size=700x316
2026-12-02 08:33:54 UTC  READINGS  places=25 letters=50 seen_sha256=b49bc997fea2c5322e93511e9e56134e8b596473efd3db4a5a42c76ec49b38bb
2026-12-02 08:35:55 UTC  CROP  X01 X01_c01.jpg scan_box=434,170,483,259 size=385x700 on=G01
2026-12-02 08:38:39 UTC  APPLY  places=25 changed=6 page_sha256=5ea47bdeca6d2cee7c6083171102ad39487eee942c0789b60ef9e86b1f7f428c answers_sha256=bbcc998d65b22833a282228444bf169481741c054c2c2a76334017ef9723712f unknown_commands=0
2026-12-02 08:38:39 UTC  DONE  all conditions hold
2026-12-02 09:03:05 UTC  DONE  all conditions hold
```
