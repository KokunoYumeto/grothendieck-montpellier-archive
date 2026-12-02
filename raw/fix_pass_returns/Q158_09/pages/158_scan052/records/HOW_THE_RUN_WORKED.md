# How the run worked: Q158_09_158_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_09_158_052

Page: cote 158, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:28:54 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=30
2026-12-02 09:31:02 UTC  CROP  P01 P01_c01.jpg scan_box=1133,57,1238,139 size=700x547
2026-12-02 09:31:03 UTC  CROP  P02 P02_c01.jpg scan_box=947,148,1152,249 size=700x345
2026-12-02 09:31:03 UTC  CROP  P03 P03_c01.jpg scan_box=472,237,814,350 size=700x231
2026-12-02 09:31:03 UTC  CROP  P03 P03_c02.jpg scan_box=890,229,1222,353 size=700x261
2026-12-02 09:31:03 UTC  CROP  P04 P04_c01.jpg scan_box=682,353,847,446 size=700x395
2026-12-02 09:31:03 UTC  CROP  P05 P05_c01.jpg scan_box=1016,326,1115,410 size=700x594
2026-12-02 09:31:03 UTC  CROP  P07 P07_c01.jpg scan_box=779,442,895,528 size=700x519
2026-12-02 09:31:03 UTC  CROP  P08 P08_c01.jpg scan_box=250,588,371,671 size=700x480
2026-12-02 09:31:04 UTC  CROP  P12 P12_c01.jpg scan_box=825,738,1028,819 size=700x279
2026-12-02 09:31:04 UTC  CROP  P13 P13_c01.jpg scan_box=518,805,705,886 size=700x303
2026-12-02 09:31:04 UTC  CROP  P15 P15_c01.jpg scan_box=592,925,1020,1020 size=700x155
2026-12-02 09:31:04 UTC  CROP  P16 P16_c01.jpg scan_box=446,1018,1225,1144 size=700x113
2026-12-02 09:31:04 UTC  CROP  P17 P17_c01.jpg scan_box=249,1157,569,1291 size=700x293
2026-12-02 09:31:04 UTC  CROP  P19 P19_c01.jpg scan_box=1179,1437,1391,1545 size=700x357
2026-12-02 09:31:04 UTC  CROP  P19 P19_c02.jpg scan_box=1179,1507,1558,1624 size=700x216
2026-12-02 09:31:05 UTC  CROP  P20 P20_c01.jpg scan_box=1024,2153,1610,2210 size=700x68 on=G04
2026-12-02 09:31:05 UTC  CROP  P21 P21_c01.jpg scan_box=664,2157,876,2215 size=700x192 on=G04
2026-12-02 09:31:05 UTC  CROP  P22 P22_c01.jpg scan_box=1109,2109,1529,2162 size=700x88 on=G04
2026-12-02 09:31:05 UTC  CROP  P23 P23_c01.jpg scan_box=1140,1996,1514,2042 size=700x86
2026-12-02 09:31:05 UTC  CROP  P24 P24_c01.jpg scan_box=351,2000,756,2048 size=700x83
2026-12-02 09:31:05 UTC  CROP  P25 P25_c01.jpg scan_box=1228,1966,1429,2005 size=700x136
2026-12-02 09:31:05 UTC  CROP  P26 P26_c01.jpg scan_box=239,1968,870,2012 size=700x49
2026-12-02 09:31:06 UTC  CROP  P27 P27_c01.jpg scan_box=242,1930,868,1980 size=700x56
2026-12-02 09:31:06 UTC  CROP  P28 P28_c01.jpg scan_box=1142,1844,1489,1912 size=700x137 on=G03
2026-12-02 09:31:06 UTC  CROP  P29 P29_c01.jpg scan_box=1135,1764,1608,1836 size=700x107 on=G03
2026-12-02 09:31:06 UTC  CROP  P30 P30_c01.jpg scan_box=765,1774,879,1843 size=700x424 on=G03
2026-12-02 09:32:26 UTC  READINGS  places=24 letters=48 seen_sha256=f916b90ff6c47034b1e0c4e57875a8f0b24c109c40e68d3cdfaaaeda6c777c24
2026-12-02 09:33:47 UTC  CROP  P16 P16_c02.jpg scan_box=451,1035,809,1128 size=700x182
2026-12-02 09:33:47 UTC  CROP  P16 P16_c03.jpg scan_box=841,1021,1242,1114 size=700x162
2026-12-02 09:35:28 UTC  APPLY  places=24 changed=1 page_sha256=0572c161477403018f6bd95038006cfaaaedc7a295a6a3a6a7517c0bd4ec3b5c answers_sha256=4286f838dea47293216cce5ba1e1f7ae4d04d23b16dec48acb526a6db8f1b418 unknown_commands=0
2026-12-02 09:35:28 UTC  DONE  all conditions hold
2026-12-02 09:53:03 UTC  DONE  all conditions hold
```
