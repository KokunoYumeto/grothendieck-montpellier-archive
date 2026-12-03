# How the run worked: Q157x5_66_157-5_333

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_66_157-5_333

Page: cote 157-5, scan 333. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:29 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-03 16:01:33 UTC  CROP  P01 P01_c01.jpg scan_box=755,217,904,294 size=700x362
2026-12-03 16:01:34 UTC  CROP  P02 P02_c01.jpg scan_box=237,374,295,446 size=564x700
2026-12-03 16:01:34 UTC  CROP  P03 P03_c01.jpg scan_box=851,352,1025,484 size=700x531
2026-12-03 16:01:34 UTC  CROP  P03 P03_c02.jpg scan_box=946,426,1176,514 size=700x268
2026-12-03 16:01:34 UTC  CROP  P04 P04_c01.jpg scan_box=458,800,622,869 size=700x295
2026-12-03 16:01:35 UTC  CROP  P06 P06_c01.jpg scan_box=1449,740,1550,840 size=700x693
2026-12-03 16:01:35 UTC  CROP  P07 P07_c01.jpg scan_box=1091,868,1270,956 size=700x344
2026-12-03 16:01:35 UTC  CROP  P08 P08_c01.jpg scan_box=913,987,1146,1144 size=700x472
2026-12-03 16:01:35 UTC  CROP  P09 P09_c01.jpg scan_box=418,1156,664,1268 size=700x319
2026-12-03 16:01:35 UTC  CROP  P11 P11_c01.jpg scan_box=313,1381,801,1544 size=700x234
2026-12-03 16:01:36 UTC  CROP  P11 P11_c02.jpg scan_box=1352,323,1672,447 size=700x271 on=page.jpg
2026-12-03 16:01:36 UTC  CROP  P11 P11_c03.jpg scan_box=484,1556,962,1736 size=700x264
2026-12-03 16:01:36 UTC  CROP  P13 P13_c01.jpg scan_box=707,2037,1002,2196 size=700x377
2026-12-03 16:02:55 UTC  READINGS  places=10 letters=10 seen_sha256=995c3cfbfa135b5aa505815dc171c4bfb78acc8dfd8f51a447de51c9c7a99034
2026-12-03 16:05:46 UTC  APPLY  places=10 changed=9 page_sha256=2304375fd0c23d4e22d8db93476111b1a7c0345a78500053cda660de7b16cbb4 answers_sha256=02fd8ce40fabd9caff78b42562e67588cc95a8b88e5803ce31d56ecb2994eccb unknown_commands=0
2026-12-03 16:05:47 UTC  DONE  all conditions hold
2026-12-03 16:14:00 UTC  DONE  all conditions hold
```
