# How the run worked: Q84_05_84_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_05_84_078

Page: cote 84, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 13:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:22 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 12:52:16 UTC  CROP  P04 P04_c01.jpg scan_box=193,238,344,306 size=700x315
2026-12-02 12:52:17 UTC  CROP  P05 P05_c01.jpg scan_box=700,214,781,296 size=691x700
2026-12-02 12:52:17 UTC  CROP  P07 P07_c01.jpg scan_box=566,406,973,531 size=700x215 on=page.jpg
2026-12-02 12:52:17 UTC  CROP  P08 P08_c01.jpg scan_box=662,712,740,795 size=658x700
2026-12-02 12:52:17 UTC  CROP  P09 P09_c01.jpg scan_box=1383,626,1671,750 size=700x301 on=page.jpg
2026-12-02 12:52:17 UTC  CROP  P10 P10_c01.jpg scan_box=675,764,846,884 size=700x491
2026-12-02 12:52:18 UTC  CROP  P11 P11_c01.jpg scan_box=1208,764,1265,838 size=539x700
2026-12-02 12:52:18 UTC  CROP  P12 P12_c01.jpg scan_box=476,907,1152,1002 size=700x98
2026-12-02 12:52:18 UTC  CROP  P13 P13_c01.jpg scan_box=741,976,1201,1055 size=700x120
2026-12-02 12:52:18 UTC  CROP  P14 P14_c01.jpg scan_box=490,1078,861,1169 size=700x172
2026-12-02 12:52:18 UTC  CROP  P14 P14_c02.jpg scan_box=963,1014,1479,1120 size=700x144
2026-12-02 12:52:19 UTC  CROP  P15 P15_c01.jpg scan_box=546,1180,942,1304 size=700x219
2026-12-02 12:52:19 UTC  CROP  P16 P16_c01.jpg scan_box=296,1327,475,1403 size=700x297
2026-12-02 12:52:19 UTC  CROP  P17 P17_c01.jpg scan_box=607,1393,949,1517 size=700x254
2026-12-02 12:52:19 UTC  CROP  P18 P18_c01.jpg scan_box=340,1510,504,1601 size=700x388
2026-12-02 12:52:20 UTC  CROP  P19 P19_c01.jpg scan_box=1336,1404,1675,1536 size=700x273 on=page.jpg
2026-12-02 12:52:20 UTC  CROP  P21 P21_c01.jpg scan_box=721,1947,938,2118 size=700x552
2026-12-02 12:52:20 UTC  CROP  P22 P22_c01.jpg scan_box=923,2099,1001,2169 size=700x628
2026-12-02 12:52:20 UTC  CROP  P24 P24_c01.jpg scan_box=492,2229,560,2297 size=700x700
2026-12-02 12:53:55 UTC  READINGS  places=17 letters=33 seen_sha256=8973eaab1f7f0c36b4e79a6d0a709bfbf10ded15573d4751b3836e1928ceb3c1
2026-12-02 12:54:54 UTC  CROP  P22 P22_c02.jpg scan_box=692,2130,853,2196 size=700x287
2026-12-02 12:54:54 UTC  CROP  X01 X01_c01.jpg scan_box=799,1159,929,1274 size=700x619 on=G04
2026-12-02 12:56:14 UTC  APPLY  places=17 changed=5 page_sha256=aaf29643833d11bf640a86680403fc34bbaed7b192e1b93d2cdce2f82de5060c answers_sha256=aa334624362e85c462fd8a88b8ac7d6f42106df309eee335f978031062473c35 unknown_commands=0
2026-12-02 12:56:14 UTC  DONE  all conditions hold
2026-12-02 13:19:55 UTC  DONE  all conditions hold
```
