# How the run worked: Q57_40_57_292

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_40_57_292

Page: cote 57, scan 292. Written by tools/done.py from out/progress.log, 2026-12-03 15:16:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:31 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=17
2026-12-03 15:11:20 UTC  CROP  P05 P05_c01.jpg scan_box=1337,504,1555,605 size=700x324
2026-12-03 15:11:21 UTC  CROP  P06 P06_c01.jpg scan_box=632,715,885,794 size=700x219
2026-12-03 15:11:21 UTC  CROP  P08 P08_c01.jpg scan_box=280,1004,444,1082 size=700x333
2026-12-03 15:11:21 UTC  CROP  P09 P09_c01.jpg scan_box=374,1089,673,1157 size=700x159
2026-12-03 15:11:22 UTC  CROP  P10 P10_c01.jpg scan_box=797,1092,874,1148 size=700x509
2026-12-03 15:11:22 UTC  CROP  P12 P12_c01.jpg scan_box=421,1156,815,1222 size=700x117
2026-12-03 15:11:22 UTC  CROP  P13 P13_c01.jpg scan_box=462,1230,616,1284 size=700x245
2026-12-03 15:11:22 UTC  CROP  P15 P15_c01.jpg scan_box=424,1311,732,1371 size=700x136
2026-12-03 15:11:22 UTC  CROP  P16 P16_c01.jpg scan_box=637,1381,786,1447 size=700x310
2026-12-03 15:11:23 UTC  CROP  P17 P17_c01.jpg scan_box=427,1451,629,1539 size=700x305
2026-12-03 15:11:54 UTC  CROP  P11 P11_c01.jpg scan_box=1412,1082,1663,1159 size=700x215 on=G02
2026-12-03 15:12:55 UTC  READINGS  places=11 letters=22 seen_sha256=e7d3d91073339ed5b6c138034c526dd9561085ac4114b41d2f4f8c4e9b125f87
2026-12-03 15:14:42 UTC  CROP  X01 X01_c01.jpg scan_box=1372,716,1587,805 size=700x290 on=G02
2026-12-03 15:14:42 UTC  CROP  X02 X02_c01.jpg scan_box=1490,1086,1587,1154 size=700x491 on=G02
2026-12-03 15:16:29 UTC  APPLY  places=11 changed=8 page_sha256=9753629445e2352d0cfd52e2603a005bb98c3d7fc856ec88a01fd1678206fca5 answers_sha256=748a28c19396c00c8a886ae6f1f013fcd35d1cfa874ee76b2ecf9e0cbc24f674 unknown_commands=0
2026-12-03 15:16:29 UTC  DONE  all conditions hold
```
