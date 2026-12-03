# How the run worked: Q156x9_24_156-9_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_24_156-9_123

Page: cote 156-9, scan 123. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:56 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-03 15:11:01 UTC  CROP  P01 P01_c01.jpg scan_box=250,158,467,232 size=700x239
2026-12-03 15:11:02 UTC  CROP  P02 P02_c01.jpg scan_box=363,267,718,382 size=700x227
2026-12-03 15:11:02 UTC  CROP  P03 P03_c01.jpg scan_box=997,233,1082,347 size=522x700
2026-12-03 15:11:02 UTC  CROP  P04 P04_c01.jpg scan_box=1073,369,1196,455 size=700x489
2026-12-03 15:11:02 UTC  CROP  P05 P05_c01.jpg scan_box=915,478,1081,609 size=700x552
2026-12-03 15:11:03 UTC  CROP  P06 P06_c01.jpg scan_box=221,660,469,770 size=700x310
2026-12-03 15:11:03 UTC  CROP  P07 P07_c01.jpg scan_box=482,879,733,969 size=700x251
2026-12-03 15:11:03 UTC  CROP  P08 P08_c01.jpg scan_box=557,1070,628,1171 size=492x700
2026-12-03 15:11:03 UTC  CROP  P09 P09_c01.jpg scan_box=741,1062,832,1145 size=700x638
2026-12-03 15:11:04 UTC  CROP  P10 P10_c01.jpg scan_box=1192,1063,1303,1113 size=700x315
2026-12-03 15:11:04 UTC  CROP  P11 P11_c01.jpg scan_box=1379,1113,1565,1243 size=700x489
2026-12-03 15:11:04 UTC  CROP  P12 P12_c01.jpg scan_box=879,1494,991,1561 size=700x419
2026-12-03 15:11:04 UTC  CROP  P13 P13_c01.jpg scan_box=422,1596,658,1716 size=700x356
2026-12-03 15:11:04 UTC  CROP  P14 P14_c01.jpg scan_box=826,1564,1011,1698 size=700x507
2026-12-03 15:11:05 UTC  CROP  P15 P15_c01.jpg scan_box=1084,1551,1347,1687 size=700x362
2026-12-03 15:11:05 UTC  CROP  P16 P16_c01.jpg scan_box=1454,1534,1648,1640 size=700x382
2026-12-03 15:11:05 UTC  CROP  P17 P17_c01.jpg scan_box=416,1692,661,1806 size=700x326
2026-12-03 15:11:05 UTC  CROP  P19 P19_c01.jpg scan_box=1040,1656,1549,1769 size=700x155
2026-12-03 15:11:05 UTC  CROP  P22 P22_c01.jpg scan_box=1125,1749,1403,1873 size=700x312
2026-12-03 15:11:06 UTC  CROP  P23 P23_c01.jpg scan_box=1439,1766,1639,1836 size=700x245
2026-12-03 15:11:06 UTC  CROP  P25 P25_c01.jpg scan_box=1322,2064,1412,2112 size=700x373
2026-12-03 15:12:21 UTC  READINGS  places=21 letters=40 seen_sha256=ab1dc6f15a879c4e8edafcf147faee30ed32b63067ef18bc5473d7baeafbe630
2026-12-03 15:14:45 UTC  CROP  P22 P22_c02.jpg scan_box=1125,1760,1237,1868 size=700x675
2026-12-03 15:14:45 UTC  CROP  X01 X01_c01.jpg scan_box=956,1364,1085,1466 size=700x553 on=G04
2026-12-03 15:16:35 UTC  APPLY  places=21 changed=12 page_sha256=0fa00353a605481d99450584ed17908a9d13e8a815323fa8dae9fb92067bbe4b answers_sha256=3eed63d9cecf72ed849097c7c308433057cc8b1cca753b76527672996e05192f unknown_commands=0
2026-12-03 15:16:35 UTC  DONE  all conditions hold
2026-12-03 15:37:39 UTC  DONE  all conditions hold
```
