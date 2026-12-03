# How the run worked: Q156x9_14_156-9_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_14_156-9_071

Page: cote 156-9, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:52 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-03 15:41:47 UTC  CROP  P01 P01_c01.jpg scan_box=280,126,894,232 size=700x121
2026-12-03 15:41:47 UTC  CROP  P02 P02_c01.jpg scan_box=604,218,950,300 size=700x166
2026-12-03 15:41:48 UTC  CROP  P02 P02_c02.jpg scan_box=942,220,1147,297 size=700x263
2026-12-03 15:41:48 UTC  CROP  P03 P03_c01.jpg scan_box=456,376,539,433 size=700x481
2026-12-03 15:41:49 UTC  CROP  P03 P03_c02.jpg scan_box=694,342,976,433 size=700x226
2026-12-03 15:41:50 UTC  CROP  P04 P04_c01.jpg scan_box=746,515,1101,596 size=700x160
2026-12-03 15:41:50 UTC  CROP  P04 P04_c02.jpg scan_box=1106,514,1586,605 size=700x133
2026-12-03 15:41:51 UTC  CROP  P05 P05_c01.jpg scan_box=435,631,753,738 size=700x236
2026-12-03 15:41:52 UTC  CROP  P06 P06_c01.jpg scan_box=305,770,612,899 size=700x294
2026-12-03 15:41:53 UTC  CROP  P07 P07_c01.jpg scan_box=294,902,472,991 size=700x350
2026-12-03 15:41:53 UTC  CROP  P11 P11_c01.jpg scan_box=574,1331,1094,1437 size=700x143
2026-12-03 15:41:54 UTC  CROP  P12 P12_c01.jpg scan_box=967,1404,1074,1510 size=700x693
2026-12-03 15:41:54 UTC  CROP  P13 P13_c01.jpg scan_box=639,1545,833,1628 size=700x299
2026-12-03 15:41:55 UTC  CROP  P15 P15_c01.jpg scan_box=1419,1477,1663,1569 size=700x264
2026-12-03 15:41:55 UTC  CROP  P15 P15_c02.jpg scan_box=298,1664,467,1753 size=700x369
2026-12-03 15:41:56 UTC  CROP  P16 P16_c01.jpg scan_box=778,1701,1120,1824 size=700x252
2026-12-03 15:41:56 UTC  CROP  P17 P17_c01.jpg scan_box=867,1978,1191,2068 size=700x194 on=G05
2026-12-03 15:41:57 UTC  CROP  P18 P18_c01.jpg scan_box=710,2174,1045,2269 size=700x199
2026-12-03 15:41:58 UTC  CROP  P18 P18_c02.jpg scan_box=966,2258,1248,2345 size=700x216
2026-12-03 15:41:59 UTC  CROP  P19 P19_c01.jpg scan_box=15,1327,523,1862 size=665x700 on=page.jpg
2026-12-03 15:44:41 UTC  CROP  P02 P02_c03.jpg scan_box=282,313,517,398 size=700x253
2026-12-03 15:44:41 UTC  CROP  P04 P04_c03.jpg scan_box=1492,513,1592,584 size=700x497
2026-12-03 15:44:42 UTC  CROP  P16 P16_c02.jpg scan_box=929,1749,1010,1827 size=700x674 on=G05
2026-12-03 15:45:23 UTC  READINGS  places=15 letters=30 seen_sha256=ea7ed5ea5806e4269ffc9e503cfb114f5ddda46335f76fb5609736b96435b0b1
2026-12-03 15:50:24 UTC  APPLY  places=15 changed=10 page_sha256=7938a38128c408f6760fe806736d4ab7a934ccda88816fb3965c35564530cab6 answers_sha256=36d5b4aae13943c35dff3ab7c6cc4eb0acd40e1c9a3dc8bf8d828b3f8dccdb74 unknown_commands=0
2026-12-03 15:50:24 UTC  DONE  all conditions hold
2026-12-03 15:51:03 UTC  DONE  all conditions hold
```
