# How the run worked: Q93_20_93_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_20_93_033

Page: cote 93, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:40:58 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-03 08:42:33 UTC  CROP  P01 P01_c01.jpg scan_box=618,124,791,213 size=700x360
2026-12-03 08:42:33 UTC  CROP  P01 P01_c02.jpg scan_box=866,136,1271,223 size=700x150
2026-12-03 08:42:34 UTC  CROP  P02 P02_c01.jpg scan_box=1025,225,1121,299 size=700x540
2026-12-03 08:42:34 UTC  CROP  P04 P04_c01.jpg scan_box=1053,276,1236,360 size=700x321
2026-12-03 08:42:34 UTC  CROP  P05 P05_c01.jpg scan_box=694,492,821,573 size=700x446
2026-12-03 08:42:34 UTC  CROP  P06 P06_c01.jpg scan_box=639,574,960,673 size=700x216
2026-12-03 08:42:34 UTC  CROP  P07 P07_c01.jpg scan_box=1066,945,1234,1009 size=700x267
2026-12-03 08:42:34 UTC  CROP  P09 P09_c01.jpg scan_box=540,1058,737,1145 size=700x309
2026-12-03 08:42:34 UTC  CROP  P10 P10_c01.jpg scan_box=259,1171,444,1262 size=700x344
2026-12-03 08:42:35 UTC  CROP  P13 P13_c01.jpg scan_box=681,1514,1178,1627 size=700x159
2026-12-03 08:42:35 UTC  CROP  P14 P14_c01.jpg scan_box=1206,1557,1634,1635 size=700x128
2026-12-03 08:42:35 UTC  CROP  P15 P15_c01.jpg scan_box=15,78,235,306 size=675x700 on=page.jpg
2026-12-03 08:42:35 UTC  CROP  P16 P16_c01.jpg scan_box=11,587,235,1035 size=350x700 on=page.jpg
2026-12-03 08:42:35 UTC  CROP  P17 P17_c01.jpg scan_box=11,1124,255,1497 size=458x700 on=page.jpg
2026-12-03 08:44:19 UTC  CROP  P14 P14_c02.jpg scan_box=1206,1512,1390,1581 size=700x262
2026-12-03 08:44:19 UTC  CROP  P09 P09_c02.jpg scan_box=540,1044,1071,1148 size=700x137
2026-12-03 08:44:19 UTC  CROP  P07 P07_c02.jpg scan_box=897,854,1185,927 size=700x177
2026-12-03 08:44:20 UTC  READINGS  places=14 letters=27 seen_sha256=25df499ee4176e842ad23710c64483f75078a3c91888ae8695b656a56f6413e8
2026-12-03 08:47:22 UTC  APPLY  places=14 changed=5 page_sha256=1125622ae2f8d0fe7a23c596e15d1aed6f5284fd29aa677a7b564e37ee23489a answers_sha256=273a9e8d54fab372543d900c271e377ced6005ca8c1ad0bf73f9f6694271ed35 unknown_commands=1
2026-12-03 08:47:23 UTC  DONE  all conditions hold
```
