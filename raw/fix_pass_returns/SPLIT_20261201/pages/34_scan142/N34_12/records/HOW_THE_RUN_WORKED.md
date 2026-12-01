# How the run worked: N34_12_34_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_142

Page: cote 34, scan 142. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:43:44 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=8
2026-12-01 17:44:17 UTC  CROP  P05 P05_c01.jpg scan_box=1232,208,1314,282 size=700x632
2026-12-01 17:44:18 UTC  CROP  P12 P12_c01.jpg scan_box=693,616,781,688 size=700x573
2026-12-01 17:44:18 UTC  CROP  P23 P23_c01.jpg scan_box=426,1219,574,1319 size=700x473
2026-12-01 17:44:19 UTC  CROP  P25 P25_c01.jpg scan_box=1053,1198,1211,1257 size=700x261
2026-12-01 17:44:20 UTC  CROP  P29 P29_c01.jpg scan_box=1274,1322,1367,1385 size=700x474
2026-12-01 17:44:21 UTC  CROP  P34 P34_c01.jpg scan_box=294,1659,451,1721 size=700x276
2026-12-01 17:44:22 UTC  CROP  P34 P34_c02.jpg scan_box=437,1665,534,1718 size=700x382
2026-12-01 17:44:23 UTC  CROP  P34 P34_c03.jpg scan_box=527,1633,700,1722 size=700x360
2026-12-01 17:45:11 UTC  READINGS  places=6 letters=11 seen_sha256=cf83bc9a70c9512645bef29b67f295e88828d813dca9c4ba94aef5879d370be2
2026-12-01 17:45:41 UTC  CROP  P34 P34_c04.jpg scan_box=524,1659,591,1707 size=700x501
2026-12-01 17:46:22 UTC  APPLY  places=6 changed=2 page_sha256=9e3abcebc47ece70e29779fb6569265bcfeb4938a941ee9bf15027d4301ecd20 answers_sha256=c3a9f1aae82592a006c54b784e9443fed49f14e434b9ef317a0918b6fdba82a6 unknown_commands=0
2026-12-01 17:46:22 UTC  DONE  all conditions hold
2026-12-01 18:10:08 UTC  DONE  all conditions hold
```
