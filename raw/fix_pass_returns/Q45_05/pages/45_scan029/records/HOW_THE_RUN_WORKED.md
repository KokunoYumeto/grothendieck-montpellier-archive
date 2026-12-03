# How the run worked: Q45_05_45_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_05_45_029

Page: cote 45, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:54 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-03 15:47:36 UTC  CROP  P01 P01_c01.jpg scan_box=342,277,796,462 size=700x285
2026-12-03 15:47:36 UTC  CROP  P01 P01_c02.jpg scan_box=675,351,1131,424 size=700x112
2026-12-03 15:47:37 UTC  CROP  P01 P01_c03.jpg scan_box=944,470,1062,548 size=700x463
2026-12-03 15:47:37 UTC  CROP  P03 P03_c01.jpg scan_box=1604,664,1738,761 size=700x507
2026-12-03 15:47:37 UTC  CROP  P04 P04_c01.jpg scan_box=724,828,1056,926 size=700x207
2026-12-03 15:47:37 UTC  CROP  P05 P05_c01.jpg scan_box=303,929,704,1033 size=700x182
2026-12-03 15:47:38 UTC  CROP  P07 P07_c01.jpg scan_box=1024,947,1140,1012 size=700x392
2026-12-03 15:47:38 UTC  CROP  P08 P08_c01.jpg scan_box=670,1013,975,1153 size=700x321
2026-12-03 15:47:38 UTC  CROP  P08 P08_c02.jpg scan_box=773,1150,1095,1249 size=700x215
2026-12-03 15:47:38 UTC  CROP  P09 P09_c01.jpg scan_box=343,1264,572,1371 size=700x327
2026-12-03 15:47:39 UTC  CROP  P12 P12_c01.jpg scan_box=1211,1258,1452,1332 size=700x215
2026-12-03 15:47:39 UTC  CROP  P15 P15_c01.jpg scan_box=1093,1360,1703,1455 size=700x109
2026-12-03 15:47:39 UTC  CROP  P16 P16_c01.jpg scan_box=1070,1429,1556,1577 size=700x213 on=page
2026-12-03 15:48:45 UTC  CROP  X01 X01_c01.jpg scan_box=454,1372,535,1471 size=573x700 on=G03
2026-12-03 15:49:39 UTC  READINGS  places=10 letters=18 seen_sha256=d7c48897f6fc2771921c12c87e5e84ba7f2396c99dff19024d6962fcf201288f
2026-12-03 15:52:52 UTC  APPLY  places=10 changed=7 page_sha256=43f2af9d635dd4e1ee2967df92605261e8c60545c04cd14006f64cb1e9ec7d91 answers_sha256=7c498ed79ea2bec284a6cddc7d6247178e30f646fc80308f2562a0bf17352cc6 unknown_commands=0
2026-12-03 15:52:52 UTC  DONE  all conditions hold
```
