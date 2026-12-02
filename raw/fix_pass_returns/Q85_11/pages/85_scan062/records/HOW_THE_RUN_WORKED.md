# How the run worked: Q85_11_85_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_11_85_062

Page: cote 85, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 12:47:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:09 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 12:36:25 UTC  CROP  P01 P01_c01.jpg scan_box=288,38,540,154 size=700x322
2026-12-02 12:36:25 UTC  CROP  P01 P01_c02.jpg scan_box=554,43,1009,232 size=700x291
2026-12-02 12:36:25 UTC  CROP  P02 P02_c01.jpg scan_box=0,353,493,513 size=700x227
2026-12-02 12:36:25 UTC  CROP  P02 P02_c02.jpg scan_box=709,343,1160,494 size=700x234
2026-12-02 12:36:25 UTC  CROP  P07 P07_c01.jpg scan_box=223,696,657,807 size=700x179
2026-12-02 12:36:26 UTC  CROP  P09 P09_c01.jpg scan_box=798,781,1256,885 size=700x159
2026-12-02 12:36:26 UTC  CROP  P10 P10_c01.jpg scan_box=1231,782,1620,880 size=700x176
2026-12-02 12:36:26 UTC  CROP  P11 P11_c01.jpg scan_box=784,861,1131,1008 size=700x297
2026-12-02 12:36:26 UTC  CROP  P12 P12_c01.jpg scan_box=175,1010,757,1196 size=700x224
2026-12-02 12:36:26 UTC  CROP  P12 P12_c02.jpg scan_box=205,1178,520,1353 size=700x389
2026-12-02 12:36:26 UTC  CROP  P13 P13_c01.jpg scan_box=161,1344,611,1577 size=700x362
2026-12-02 12:36:27 UTC  CROP  P13 P13_c02.jpg scan_box=562,1343,1168,1599 size=700x296
2026-12-02 12:36:27 UTC  CROP  P13 P13_c03.jpg scan_box=687,1563,1186,1749 size=700x261
2026-12-02 12:36:27 UTC  CROP  P13 P13_c04.jpg scan_box=494,1785,835,2000 size=700x441
2026-12-02 12:36:27 UTC  CROP  P14 P14_c01.jpg scan_box=641,1971,1272,2073 size=700x113
2026-12-02 12:36:27 UTC  CROP  P15 P15_c01.jpg scan_box=719,2062,883,2138 size=700x324
2026-12-02 12:36:28 UTC  CROP  P17 P17_c01.jpg scan_box=582,2186,1012,2352 size=700x270
2026-12-02 12:36:28 UTC  CROP  P22 P22_c01.jpg scan_box=1280,2214,1460,2311 size=700x377
2026-12-02 12:36:28 UTC  CROP  P24 P24_c01.jpg scan_box=1208,66,1604,372 size=700x541 on=G01
2026-12-02 12:36:28 UTC  CROP  P24 P24_c02.jpg scan_box=1207,327,1624,515 size=700x316 on=G02
2026-12-02 12:36:28 UTC  CROP  P27 P27_c01.jpg scan_box=0,1452,168,2039 size=200x700 on=page.jpg
2026-12-02 12:36:28 UTC  CROP  P27 P27_c02.jpg scan_box=0,953,164,1468 size=223x700 on=page.jpg
2026-12-02 12:36:29 UTC  CROP  P27 P27_c03.jpg scan_box=0,490,160,982 size=228x700 on=page.jpg
2026-12-02 12:38:55 UTC  READINGS  places=16 letters=30 seen_sha256=4fdb08b9af6eb6b6dae6d004c032f1bae8bd0a915c0a19c45360cd37454c72a5
2026-12-02 12:40:09 UTC  CROP  P01 P01_c03.jpg scan_box=99,42,240,151 size=700x541
2026-12-02 12:40:10 UTC  CROP  X01 X01_c01.jpg scan_box=1254,1677,1613,1820 size=700x279 on=G05
2026-12-02 12:45:42 UTC  APPLY  places=16 changed=13 page_sha256=d2cd901bc88a61fc10a2eb169615166c6ad8054706f22f9c7653b2bd064ed0bf answers_sha256=1f1182c4c416122187c4a55dee7bbc3d98c4f212f0950f1032665ceee2f7cac5 unknown_commands=0
2026-12-02 12:45:42 UTC  DONE  all conditions hold
2026-12-02 12:47:59 UTC  DONE  all conditions hold
```
