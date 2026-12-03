# How the run worked: Q156x8_12_156-8_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_12_156-8_064

Page: cote 156-8, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:34:24 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-03 14:35:43 UTC  CROP  P01 P01_c01.jpg scan_box=276,152,360,219 size=700x558
2026-12-03 14:35:43 UTC  CROP  P02 P02_c01.jpg scan_box=515,402,621,464 size=700x409
2026-12-03 14:35:43 UTC  CROP  P03 P03_c01.jpg scan_box=528,471,743,569 size=700x319
2026-12-03 14:35:43 UTC  CROP  P03 P03_c02.jpg scan_box=756,454,1024,551 size=700x253
2026-12-03 14:35:43 UTC  CROP  P06 P06_c01.jpg scan_box=608,795,706,859 size=700x457
2026-12-03 14:35:44 UTC  CROP  P08 P08_c01.jpg scan_box=1196,738,1660,836 size=700x148 on=G03
2026-12-03 14:35:44 UTC  CROP  P09 P09_c01.jpg scan_box=1195,813,1294,900 size=700x615
2026-12-03 14:35:44 UTC  CROP  P10 P10_c01.jpg scan_box=548,967,846,1058 size=700x214
2026-12-03 14:35:44 UTC  CROP  P11 P11_c01.jpg scan_box=270,1126,373,1205 size=700x537
2026-12-03 14:35:44 UTC  CROP  P12 P12_c01.jpg scan_box=817,1076,1310,1156 size=700x114
2026-12-03 14:35:44 UTC  CROP  P13 P13_c01.jpg scan_box=1060,1160,1212,1252 size=700x424
2026-12-03 14:35:45 UTC  CROP  P15 P15_c01.jpg scan_box=865,1480,1247,1571 size=700x167
2026-12-03 14:35:45 UTC  CROP  P16 P16_c01.jpg scan_box=459,1713,551,1807 size=685x700
2026-12-03 14:35:45 UTC  CROP  P16 P16_c02.jpg scan_box=631,1678,995,1790 size=700x215
2026-12-03 14:35:45 UTC  CROP  P16 P16_c03.jpg scan_box=994,1631,1364,1804 size=700x327
2026-12-03 14:35:45 UTC  CROP  P17 P17_c01.jpg scan_box=884,1879,1194,1964 size=700x192
2026-12-03 14:35:45 UTC  CROP  P18 P18_c01.jpg scan_box=763,1962,1220,2081 size=700x182
2026-12-03 14:35:46 UTC  CROP  P19 P19_c01.jpg scan_box=1058,2065,1234,2126 size=700x243
2026-12-03 14:35:46 UTC  CROP  P20 P20_c01.jpg scan_box=474,2279,618,2338 size=700x287
2026-12-03 14:35:46 UTC  CROP  P21 P21_c01.jpg scan_box=1341,2214,1608,2322 size=700x283
2026-12-03 14:36:50 UTC  READINGS  places=19 letters=36 seen_sha256=34b808bd10afa429a05f9659188430cb881171f2f4ee9281f4dbc2fa69aacaeb
2026-12-03 14:37:58 UTC  CROP  P18 P18_c02.jpg scan_box=1126,1961,1230,2038 size=700x518
2026-12-03 14:37:58 UTC  CROP  P18 P18_c03.jpg scan_box=997,2015,1089,2076 size=700x464
2026-12-03 14:37:58 UTC  CROP  X01 X01_c01.jpg scan_box=939,1337,1060,1412 size=700x434 on=G04
2026-12-03 14:40:18 UTC  APPLY  places=19 changed=4 page_sha256=d8216750a7f525694c75c346ec4f42c30baf2f3eb043646a950a3cc01997c9e6 answers_sha256=1ec33bc5ce078cbdcfa40edcc7c1c4da9f19066b206eb2f00d422fdf2b61a72c unknown_commands=0
2026-12-03 14:40:18 UTC  DONE  all conditions hold
2026-12-03 14:49:04 UTC  DONE  all conditions hold
```
