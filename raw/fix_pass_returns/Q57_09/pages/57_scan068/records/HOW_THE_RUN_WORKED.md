# How the run worked: Q57_09_57_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_09_57_068

Page: cote 57, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 14:26:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:20:34 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=13
2026-12-03 14:21:48 UTC  CROP  P02 P02_c01.jpg scan_box=674,377,783,443 size=700x424
2026-12-03 14:21:48 UTC  CROP  P03 P03_c01.jpg scan_box=1275,475,1351,539 size=700x589
2026-12-03 14:21:48 UTC  CROP  P04 P04_c01.jpg scan_box=1045,610,1277,680 size=700x211
2026-12-03 14:21:49 UTC  CROP  P05 P05_c01.jpg scan_box=579,748,705,804 size=700x311
2026-12-03 14:21:49 UTC  CROP  P07 P07_c01.jpg scan_box=807,1010,1115,1089 size=700x180
2026-12-03 14:21:49 UTC  CROP  P08 P08_c01.jpg scan_box=610,1123,936,1208 size=700x183
2026-12-03 14:21:49 UTC  CROP  P08 P08_c02.jpg scan_box=938,1120,1216,1202 size=700x206
2026-12-03 14:21:49 UTC  CROP  P09 P09_c01.jpg scan_box=361,1302,559,1360 size=700x205
2026-12-03 14:21:49 UTC  CROP  P10 P10_c01.jpg scan_box=721,1446,938,1517 size=700x229
2026-12-03 14:21:50 UTC  CROP  P11 P11_c01.jpg scan_box=1076,1548,1293,1616 size=700x219
2026-12-03 14:21:50 UTC  CROP  P12 P12_c01.jpg scan_box=1237,1628,1326,1696 size=700x535
2026-12-03 14:21:50 UTC  CROP  P13 P13_c01.jpg scan_box=1376,1803,1537,1878 size=700x326
2026-12-03 14:21:50 UTC  CROP  P14 P14_c01.jpg scan_box=30,72,285,297 size=700x618 on=page.jpg
2026-12-03 14:21:50 UTC  CROP  P15 P15_c01.jpg scan_box=757,15,1510,141 size=700x117 on=page.jpg
2026-12-03 14:23:30 UTC  READINGS  places=13 letters=25 seen_sha256=2eaf6bba6e0a4cb140551186abab97bc3238c7092ac041b72ccd34f075b217d5
2026-12-03 14:24:50 UTC  CROP  P05 P05_c02.jpg scan_box=744,796,901,851 size=700x245
2026-12-03 14:24:50 UTC  CROP  P09 P09_c02.jpg scan_box=861,1343,1023,1415 size=700x311
2026-12-03 14:24:51 UTC  CROP  P14 P14_c02.jpg scan_box=110,118,272,224 size=700x458 on=G01
2026-12-03 14:26:30 UTC  APPLY  places=13 changed=3 page_sha256=6a55787cfe7495bb86200df570186f10e3cf4d87a530fec9c19e97f49e7fe8f9 answers_sha256=ec61cd490c65b23e6e19365b8dafe8f9cbac77fe44fa6de1f57d804727a34122 unknown_commands=0
2026-12-03 14:26:30 UTC  DONE  all conditions hold
```
