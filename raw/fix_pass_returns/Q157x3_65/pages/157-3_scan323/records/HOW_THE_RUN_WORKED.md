# How the run worked: Q157x3_65_157-3_323

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_65_157-3_323

Page: cote 157-3, scan 323. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:26 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=22
2026-12-03 20:10:36 UTC  CROP  P01 P01_c01.jpg scan_box=204,68,302,175 size=641x700
2026-12-03 20:10:36 UTC  CROP  P02 P02_c01.jpg scan_box=285,45,836,181 size=700x173
2026-12-03 20:10:37 UTC  CROP  P02 P02_c02.jpg scan_box=767,29,1354,181 size=700x181
2026-12-03 20:10:37 UTC  CROP  P03 P03_c01.jpg scan_box=236,475,1195,645 size=700x124
2026-12-03 20:10:37 UTC  CROP  P08 P08_c01.jpg scan_box=796,1186,1089,1292 size=700x253
2026-12-03 20:10:37 UTC  CROP  P09 P09_c01.jpg scan_box=1042,1244,1213,1350 size=700x434
2026-12-03 20:10:37 UTC  CROP  P10 P10_c01.jpg scan_box=412,1438,524,1543 size=700x656
2026-12-03 20:10:37 UTC  CROP  P11 P11_c01.jpg scan_box=565,1414,660,1512 size=679x700
2026-12-03 20:10:37 UTC  CROP  P12 P12_c01.jpg scan_box=656,1438,778,1504 size=700x379
2026-12-03 20:10:37 UTC  CROP  P13 P13_c01.jpg scan_box=1172,1382,1300,1491 size=700x596
2026-12-03 20:10:37 UTC  CROP  P14 P14_c01.jpg scan_box=274,1627,850,1755 size=700x156
2026-12-03 20:10:37 UTC  CROP  P20 P20_c01.jpg scan_box=556,2007,866,2181 size=700x393
2026-12-03 20:10:37 UTC  CROP  P20 P20_c02.jpg scan_box=713,1999,1108,2232 size=700x413
2026-12-03 20:10:55 UTC  READINGS  places=11 letters=11 seen_sha256=21fb62945ec19f881f5e7cf4da0fb62a97484c2b67bf2abc9b4cab159c114146
2026-12-03 20:11:02 UTC  CROP  P04 P04_c01.jpg scan_box=754,594,926,739 size=700x590
2026-12-03 20:11:02 UTC  CROP  P24 P24_c01.jpg scan_box=33,827,224,1053 size=592x700
2026-12-03 20:11:02 UTC  CROP  X01 X01_c01.jpg scan_box=394,1409,803,1618 size=700x358 on=G03
2026-12-03 20:11:38 UTC  APPLY  places=11 changed=8 page_sha256=b02817c6388a5e8efcf96decf1cb8fa773eb667374949d27f57bcb3c4c7dbc51 answers_sha256=a27a5ebcbbb39bbfa0e52c54745983515d19bef9a784f3930b623c7dc3ad0137 unknown_commands=0
2026-12-03 20:11:38 UTC  DONE  all conditions hold
2026-12-03 20:14:58 UTC  DONE  all conditions hold
```
