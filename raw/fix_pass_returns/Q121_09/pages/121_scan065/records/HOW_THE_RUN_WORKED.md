# How the run worked: Q121_09_121_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_09_121_065

Page: cote 121, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| low | 7 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 3 |
| kept, on a close-up | 19 |
| kept, without a close-up | 1 |

Changed without a close-up: P26 (none (G02 x0.75)), P31 (none (G02 x0.75)), P33 (none (G02 x0.75)).

## The log

```
2026-12-02 08:21:32 UTC  PLACES  places=26 pictures=3 his=0 placed_by_map=35
2026-12-02 08:23:34 UTC  CROP  P01 P01_c01.jpg scan_box=163,53,383,120 size=700x213
2026-12-02 08:23:34 UTC  CROP  P02 P02_c01.jpg scan_box=38,158,120,212 size=700x461
2026-12-02 08:23:34 UTC  CROP  P03 P03_c01.jpg scan_box=40,206,128,260 size=700x430
2026-12-02 08:23:34 UTC  CROP  P05 P05_c01.jpg scan_box=41,246,117,286 size=700x368
2026-12-02 08:23:34 UTC  CROP  P07 P07_c01.jpg scan_box=260,240,831,285 size=700x55
2026-12-02 08:23:34 UTC  CROP  P08 P08_c01.jpg scan_box=41,276,154,328 size=700x322
2026-12-02 08:23:35 UTC  CROP  P09 P09_c01.jpg scan_box=822,292,1155,392 size=700x210
2026-12-02 08:23:35 UTC  CROP  P09 P09_c02.jpg scan_box=338,358,551,428 size=700x230
2026-12-02 08:23:35 UTC  CROP  P10 P10_c01.jpg scan_box=70,438,149,492 size=700x478
2026-12-02 08:23:35 UTC  CROP  P11 P11_c01.jpg scan_box=765,415,1132,475 size=700x114
2026-12-02 08:23:35 UTC  CROP  P13 P13_c01.jpg scan_box=732,460,927,511 size=700x183
2026-12-02 08:23:35 UTC  CROP  P14 P14_c01.jpg scan_box=800,467,1056,517 size=700x137
2026-12-02 08:23:36 UTC  CROP  P15 P15_c01.jpg scan_box=511,489,653,538 size=700x242
2026-12-02 08:23:36 UTC  CROP  P16 P16_c01.jpg scan_box=267,526,366,574 size=700x339
2026-12-02 08:23:36 UTC  CROP  P17 P17_c01.jpg scan_box=92,564,1136,665 size=700x68
2026-12-02 08:23:36 UTC  CROP  P19 P19_c01.jpg scan_box=672,632,818,698 size=700x316
2026-12-02 08:23:36 UTC  CROP  P20 P20_c01.jpg scan_box=417,711,520,778 size=700x455
2026-12-02 08:23:36 UTC  CROP  P21 P21_c01.jpg scan_box=771,705,853,759 size=700x461
2026-12-02 08:23:36 UTC  CROP  P22 P22_c01.jpg scan_box=866,678,952,744 size=700x537
2026-12-02 08:23:37 UTC  CROP  P23 P23_c01.jpg scan_box=183,786,265,856 size=700x598
2026-12-02 08:23:37 UTC  CROP  P24 P24_c01.jpg scan_box=378,782,477,837 size=700x389
2026-12-02 08:23:37 UTC  CROP  P27 P27_c01.jpg scan_box=265,936,350,1003 size=700x552
2026-12-02 08:23:37 UTC  CROP  P29 P29_c01.jpg scan_box=868,923,927,979 size=700x664
2026-12-02 08:23:37 UTC  CROP  P30 P30_c01.jpg scan_box=997,902,1077,973 size=700x621
2026-12-02 08:23:37 UTC  CROP  P32 P32_c01.jpg scan_box=1030,982,1150,1048 size=700x385
2026-12-02 08:23:37 UTC  CROP  P34 P34_c01.jpg scan_box=581,1319,889,1396 size=700x175
2026-12-02 08:23:38 UTC  CROP  P34 P34_c02.jpg scan_box=256,1267,456,1326 size=700x206
2026-12-02 08:24:28 UTC  CROP  P09 P09_c03.jpg scan_box=161,270,674,378 size=700x147
2026-12-02 08:24:28 UTC  CROP  P22 P22_c02.jpg scan_box=912,675,983,739 size=700x631
2026-12-02 08:25:43 UTC  READINGS  places=26 letters=52 seen_sha256=80075f80a6fe30cd1c8735d3b3827dd2cddf1f425ec97bd0ce6fe78fa355c33b
2026-12-02 08:29:14 UTC  APPLY  places=26 changed=9 page_sha256=f4287739f34f47c617587205cf6389a620db94fc532d6228847daea6593a9d9c answers_sha256=a487b7064024207aae3d7f34bbc531e4d0df16bb0840c258919999ee66a52b6e unknown_commands=0
2026-12-02 08:29:14 UTC  DONE  all conditions hold
2026-12-02 09:12:01 UTC  APPLY  places=26 changed=9 page_sha256=f4287739f34f47c617587205cf6389a620db94fc532d6228847daea6593a9d9c answers_sha256=2fc5286272fb300f264e25727e7126caee847fe99615d7cc27d20955de189a2c unknown_commands=0
2026-12-02 09:12:01 UTC  DONE  all conditions hold
2026-12-02 09:12:46 UTC  DONE  all conditions hold
```
