# How the run worked: Q157x5a_05_157-5_552

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_05_157-5_552

Page: cote 157-5, scan 552. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:43 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=21
2026-12-03 15:35:36 UTC  CROP  P04 P04_c01.jpg scan_box=764,516,993,606 size=700x275
2026-12-03 15:35:36 UTC  CROP  P10 P10_c01.jpg scan_box=271,989,548,1153 size=700x414
2026-12-03 15:35:36 UTC  CROP  P11 P11_c01.jpg scan_box=937,1196,1086,1278 size=700x385
2026-12-03 15:35:36 UTC  CROP  P12 P12_c01.jpg scan_box=1245,1143,1565,1270 size=700x278
2026-12-03 15:35:37 UTC  CROP  P13 P13_c01.jpg scan_box=251,1333,414,1447 size=700x490
2026-12-03 15:35:37 UTC  CROP  P13 P13_c02.jpg scan_box=407,1343,618,1452 size=700x362
2026-12-03 15:35:37 UTC  CROP  P14 P14_c01.jpg scan_box=623,1318,871,1430 size=700x316
2026-12-03 15:35:37 UTC  CROP  P17 P17_c01.jpg scan_box=387,1565,512,1667 size=700x571
2026-12-03 15:35:37 UTC  CROP  P18 P18_c01.jpg scan_box=746,1627,887,1719 size=700x457
2026-12-03 15:35:38 UTC  CROP  P19 P19_c01.jpg scan_box=743,1752,898,1856 size=700x470
2026-12-03 15:35:38 UTC  CROP  P21 P21_c01.jpg scan_box=269,2108,389,2206 size=700x572
2026-12-03 15:35:38 UTC  CROP  X01 X01_c01.jpg scan_box=516,796,1149,900 size=700x115 on=G02
2026-12-03 15:36:43 UTC  READINGS  places=10 letters=10 seen_sha256=5423bcba8b607649d5b0963907dceeeb88fd2be7a544ec2b561fb78e4557ff85
2026-12-03 15:38:23 UTC  CROP  X01 X01_c02.jpg scan_box=1087,2036,1213,2134 size=700x544 on=G04
2026-12-03 15:39:25 UTC  APPLY  places=10 changed=8 page_sha256=57cb42b24cf53bb47ddbf2e9920db2d1fd9c2f4342995d3c97b8ffe11eacb415 answers_sha256=fa1958c925f21928114721ce50a1b32567b6d399c9a23822d452de2bbc9fdd95 unknown_commands=0
2026-12-03 15:39:25 UTC  DONE  all conditions hold
2026-12-03 15:53:42 UTC  DONE  all conditions hold
```
