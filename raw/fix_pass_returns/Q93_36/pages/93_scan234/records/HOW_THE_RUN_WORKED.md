# How the run worked: Q93_36_93_234

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_36_93_234

Page: cote 93, scan 234. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:10 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=17
2026-12-02 13:08:37 UTC  CROP  P01 P01_c01.jpg scan_box=287,170,614,315 size=700x310
2026-12-02 13:08:37 UTC  CROP  P01 P01_c02.jpg scan_box=293,371,591,553 size=700x428
2026-12-02 13:08:38 UTC  CROP  P03 P03_c01.jpg scan_box=794,184,1108,274 size=700x201
2026-12-02 13:08:38 UTC  CROP  P04 P04_c01.jpg scan_box=818,280,1116,369 size=700x209
2026-12-02 13:08:39 UTC  CROP  P06 P06_c01.jpg scan_box=1294,636,1678,725 size=700x162
2026-12-02 13:08:39 UTC  CROP  P06 P06_c02.jpg scan_box=1297,729,1678,825 size=700x176
2026-12-02 13:08:40 UTC  CROP  P07 P07_c01.jpg scan_box=617,892,1066,1017 size=700x195
2026-12-02 13:08:40 UTC  CROP  P07 P07_c02.jpg scan_box=1128,892,1564,1023 size=700x210
2026-12-02 13:08:41 UTC  CROP  P08 P08_c01.jpg scan_box=291,1000,688,1131 size=700x231
2026-12-02 13:08:41 UTC  CROP  P09 P09_c01.jpg scan_box=1215,1008,1465,1119 size=700x311
2026-12-02 13:08:42 UTC  CROP  P10 P10_c01.jpg scan_box=318,1224,562,1355 size=700x376
2026-12-02 13:08:42 UTC  CROP  P10 P10_c02.jpg scan_box=707,1226,970,1356 size=700x346
2026-12-02 13:08:43 UTC  CROP  P11 P11_c01.jpg scan_box=387,1385,789,1492 size=700x186
2026-12-02 13:08:43 UTC  CROP  P11 P11_c02.jpg scan_box=826,1365,1299,1489 size=700x184
2026-12-02 13:08:44 UTC  CROP  P13 P13_c01.jpg scan_box=200,1618,827,1748 size=700x145
2026-12-02 13:08:44 UTC  CROP  P15 P15_c01.jpg scan_box=265,1724,602,1848 size=700x258
2026-12-02 13:08:45 UTC  CROP  P15 P15_c02.jpg scan_box=635,1727,1070,1835 size=700x174
2026-12-02 13:08:46 UTC  CROP  P16 P16_c01.jpg scan_box=1210,1728,1668,1812 size=700x128
2026-12-02 13:08:47 UTC  CROP  P17 P17_c01.jpg scan_box=597,1843,1049,1912 size=700x107
2026-12-02 13:08:47 UTC  CROP  P17 P17_c02.jpg scan_box=624,1956,1255,2057 size=700x112
2026-12-02 13:08:48 UTC  CROP  P18 P18_c01.jpg scan_box=124,291,314,442 size=700x556
2026-12-02 13:08:49 UTC  CROP  P19 P19_c01.jpg scan_box=43,479,324,595 size=700x289
2026-12-02 13:08:49 UTC  CROP  P19 P19_c02.jpg scan_box=47,578,323,715 size=700x347
2026-12-02 13:10:15 UTC  CROP  P07 P07_c03.jpg scan_box=855,900,962,1012 size=669x700
2026-12-02 13:10:16 UTC  CROP  P19 P19_c03.jpg scan_box=75,477,293,589 size=700x360
2026-12-02 13:10:16 UTC  CROP  X01 X01_c01.jpg scan_box=373,1523,562,1627 size=700x385 on=G03
2026-12-02 13:11:41 UTC  READINGS  places=15 letters=30 seen_sha256=82bb27272d4eafc9e62498543ab0236eb49b8821de538c9cd726af3c781bbb21
2026-12-02 13:18:39 UTC  APPLY  places=15 changed=7 page_sha256=6ecddcd08f78bba1dc018cbec7c24f815b3ea72978c997f0502f214b170d204c answers_sha256=6a2ed2d7318246df6d32b910bcf7c8e15a6fa712332d5ebc6209fb35edda3a55 unknown_commands=0
2026-12-02 13:18:39 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  APPLY  places=15 changed=7 page_sha256=6ecddcd08f78bba1dc018cbec7c24f815b3ea72978c997f0502f214b170d204c answers_sha256=d19ccd0c777d06649c71f9f626717369ccf3dc43f1144606e55527ba04061c0b unknown_commands=0
2026-12-02 13:27:36 UTC  DONE  all conditions hold
2026-12-02 13:29:03 UTC  DONE  all conditions hold
```
