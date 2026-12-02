# How the run worked: Q53s_01_53_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_01_53_006

Page: cote 53, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:20 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=37
2026-12-02 15:44:35 UTC  CROP  P01 P01_c01.jpg scan_box=181,204,424,272 size=700x196
2026-12-02 15:44:35 UTC  CROP  P07 P07_c01.jpg scan_box=425,728,562,822 size=700x480 on=G02
2026-12-02 15:44:35 UTC  CROP  P12 P12_c01.jpg scan_box=985,532,1598,613 size=700x92
2026-12-02 15:44:35 UTC  CROP  P13 P13_c01.jpg scan_box=221,636,1065,692 size=700x46
2026-12-02 15:44:35 UTC  CROP  P14 P14_c01.jpg scan_box=208,851,768,948 size=700x121
2026-12-02 15:44:36 UTC  CROP  P15 P15_c01.jpg scan_box=297,1047,441,1111 size=700x311
2026-12-02 15:44:36 UTC  CROP  P18 P18_c01.jpg scan_box=538,1155,678,1228 size=700x365
2026-12-02 15:44:36 UTC  CROP  P19 P19_c01.jpg scan_box=868,1223,1089,1294 size=700x225
2026-12-02 15:44:36 UTC  CROP  P20 P20_c01.jpg scan_box=1268,1221,1506,1293 size=700x212
2026-12-02 15:44:36 UTC  CROP  P21 P21_c01.jpg scan_box=1207,1280,1680,1340 size=700x89
2026-12-02 15:44:37 UTC  CROP  P24 P24_c01.jpg scan_box=1085,1334,1324,1387 size=700x155
2026-12-02 15:44:37 UTC  CROP  P25 P25_c01.jpg scan_box=915,1407,981,1476 size=670x700
2026-12-02 15:44:37 UTC  CROP  P26 P26_c01.jpg scan_box=963,1408,1075,1472 size=700x400
2026-12-02 15:44:37 UTC  CROP  P28 P28_c01.jpg scan_box=921,1476,999,1531 size=700x494
2026-12-02 15:44:38 UTC  CROP  P29 P29_c01.jpg scan_box=1163,1465,1362,1530 size=700x229
2026-12-02 15:44:38 UTC  CROP  P31 P31_c01.jpg scan_box=821,1629,1349,1711 size=700x109
2026-12-02 15:44:38 UTC  CROP  P34 P34_c01.jpg scan_box=597,2235,734,2292 size=700x291
2026-12-02 15:44:38 UTC  CROP  P35 P35_c01.jpg scan_box=738,2230,923,2296 size=700x250
2026-12-02 15:44:38 UTC  CROP  P37 P37_c01.jpg scan_box=1391,2659,1617,2743 size=700x260
2026-12-02 15:44:38 UTC  CROP  P39 P39_c01.jpg scan_box=8,1507,366,1909 size=623x700 on=page.jpg
2026-12-02 15:44:39 UTC  CROP  P40 P40_c01.jpg scan_box=4,1829,392,2208 size=700x684 on=page.jpg
2026-12-02 15:45:33 UTC  CROP  P07 P07_c02.jpg scan_box=440,484,627,553 size=700x258 on=G02
2026-12-02 15:46:37 UTC  READINGS  places=21 letters=23 seen_sha256=71594d5fc6ea0a262b6a736c02762e19486661f36d7a8ef97913ba126109846f
2026-12-02 15:47:58 UTC  CROP  P39 P39_c02.jpg scan_box=1489,1194,1715,1340 size=700x452 on=page.jpg
2026-12-02 15:47:58 UTC  CROP  X01 X01_c01.jpg scan_box=1042,2460,1215,2531 size=700x287 on=G06
2026-12-02 15:47:58 UTC  CROP  P27 P27_c01.jpg scan_box=528,1470,632,1548 size=700x525 on=G05
2026-12-02 15:49:56 UTC  APPLY  places=21 changed=10 page_sha256=22364f2db863422f59236682879b8796c9a72f58c898e150a9623520d1fbe62d answers_sha256=dc518302ebc9dc7e97824cae72f0b544dbecd78b324d813fd16974fe8a85c06c unknown_commands=0
2026-12-02 15:49:56 UTC  DONE  all conditions hold
```
