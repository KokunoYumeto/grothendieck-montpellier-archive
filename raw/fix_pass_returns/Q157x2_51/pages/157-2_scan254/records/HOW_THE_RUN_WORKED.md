# How the run worked: Q157x2_51_157-2_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_51_157-2_254

Page: cote 157-2, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:09 UTC  PLACES  places=8 pictures=8 his=0 placed_by_map=30
2026-12-03 15:26:55 UTC  CROP  P01 P01_c01.jpg scan_box=495,135,634,211 size=700x383
2026-12-03 15:26:55 UTC  CROP  P17 P17_c01.jpg scan_box=396,1261,743,1358 size=700x196
2026-12-03 15:26:55 UTC  CROP  P17 P17_c02.jpg scan_box=700,1300,1049,1389 size=700x179
2026-12-03 15:26:55 UTC  CROP  P17 P17_c03.jpg scan_box=1317,1273,1576,1349 size=700x205
2026-12-03 15:26:56 UTC  CROP  P18 P18_c01.jpg scan_box=242,1397,582,1496 size=700x204
2026-12-03 15:26:56 UTC  CROP  P24 P24_c01.jpg scan_box=1235,1520,1478,1599 size=700x228
2026-12-03 15:26:56 UTC  CROP  P25 P25_c01.jpg scan_box=331,1733,937,1838 size=700x121
2026-12-03 15:26:56 UTC  CROP  P25 P25_c02.jpg scan_box=546,1844,1004,1948 size=700x159
2026-12-03 15:26:57 UTC  CROP  P26 P26_c01.jpg scan_box=418,2049,815,2123 size=700x130
2026-12-03 15:26:57 UTC  CROP  P28 P28_c01.jpg scan_box=220,2180,979,2280 size=700x92
2026-12-03 15:26:57 UTC  CROP  P29 P29_c01.jpg scan_box=400,2254,714,2328 size=700x165
2026-12-03 15:27:50 UTC  CROP  P17 P17_c04.jpg scan_box=1473,1227,1681,1343 size=700x390 on=page.jpg
2026-12-03 15:28:13 UTC  READINGS  places=8 letters=8 seen_sha256=b38f0eef9f295bb0a0efbbd54fd59a3b68a35d53846e33dd7f29f92eb31709cf
2026-12-03 15:29:48 UTC  CROP  X01 X01_c01.jpg scan_box=627,1010,712,1057 size=700x387 on=G03
2026-12-03 15:29:48 UTC  CROP  X02 X02_c01.jpg scan_box=986,1539,1066,1584 size=700x394 on=G05
2026-12-03 15:29:48 UTC  CROP  X03 X03_c01.jpg scan_box=1004,1934,1113,1979 size=700x289 on=G07
2026-12-03 15:31:02 UTC  APPLY  places=8 changed=7 page_sha256=d7feb154aca37c0ed95631d6fd83fd96dd73e0837573758d333622d8782253fa answers_sha256=c6e7bbca926295504b084135e586bc37a4aee37160830316ca5dbbb44451ef96 unknown_commands=0
2026-12-03 15:31:02 UTC  DONE  all conditions hold
2026-12-03 15:51:47 UTC  APPLY  places=8 changed=7 page_sha256=3d2a3a1669ce2b4c147e927a688017d29e0443ee2b019b5ede6dbb8c920f21df answers_sha256=5aff783489ee46b7a6b90f383edd9f7a6518e7c7897415b1c62c1e3bddba71e0 unknown_commands=0
2026-12-03 15:51:47 UTC  DONE  all conditions hold
2026-12-03 16:04:16 UTC  DONE  all conditions hold
```
