# How the run worked: Q157x1_36_157-1_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_36_157-1_184

Page: cote 157-1, scan 184. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:07 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=22
2026-12-03 15:39:16 UTC  CROP  P01 P01_c01.jpg scan_box=194,246,651,354 size=700x165 on=G01
2026-12-03 15:39:16 UTC  CROP  P02 P02_c01.jpg scan_box=803,187,1234,291 size=700x169 on=G01
2026-12-03 15:39:17 UTC  CROP  P02 P02_c02.jpg scan_box=1203,170,1636,265 size=700x154 on=G01
2026-12-03 15:39:17 UTC  CROP  P05 P05_c01.jpg scan_box=285,622,455,764 size=700x585 on=G01
2026-12-03 15:39:17 UTC  CROP  P09 P09_c01.jpg scan_box=844,774,981,888 size=700x582 on=G02
2026-12-03 15:39:17 UTC  CROP  P10 P10_c01.jpg scan_box=1035,873,1641,991 size=700x136 on=G02
2026-12-03 15:39:18 UTC  CROP  P10 P10_c02.jpg scan_box=198,1035,611,1151 size=700x197 on=G02
2026-12-03 15:39:18 UTC  CROP  P13 P13_c01.jpg scan_box=1282,1277,1623,1382 size=700x216 on=G02
2026-12-03 15:39:18 UTC  CROP  P14 P14_c01.jpg scan_box=964,1369,1263,1461 size=700x215 on=G03
2026-12-03 15:39:19 UTC  CROP  P17 P17_c01.jpg scan_box=1120,1428,1556,1541 size=700x181 on=G03
2026-12-03 15:39:19 UTC  CROP  P23 P23_c01.jpg scan_box=9,474,440,852 size=700x614 on=G02
2026-12-03 15:39:20 UTC  CROP  P23 P23_c02.jpg scan_box=5,785,305,1213 size=491x700 on=G02
2026-12-03 15:41:45 UTC  READINGS  places=9 letters=9 seen_sha256=500ef5ab476ee36cef7a99142f9a29277cd6a7fd92e496e95070d199d8c50cdb
2026-12-03 15:44:36 UTC  CROP  X01 X01_c01.jpg scan_box=1344,1533,1678,1666 size=700x279 on=G03
2026-12-03 15:46:20 UTC  APPLY  places=9 changed=7 page_sha256=9391cbd7b0228132f7e2a98ad088770fdb1f5966b6ee26d77df7e6b39614326f answers_sha256=a7fe012b74908daf6e3475ae53f193c998e97f84b10d3979bc7ff986522a1bbc unknown_commands=0
2026-12-03 15:46:20 UTC  DONE  all conditions hold
2026-12-03 15:59:54 UTC  DONE  all conditions hold
```
