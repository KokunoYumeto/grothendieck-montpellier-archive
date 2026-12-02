# How the run worked: Q118_07_118_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_07_118_028

Page: cote 118, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:53 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-02 12:38:39 UTC  CROP  P01 P01_c01.jpg scan_box=616,66,778,186 size=700x519
2026-12-02 12:38:39 UTC  CROP  P03 P03_c01.jpg scan_box=584,799,922,1009 size=700x435
2026-12-02 12:38:39 UTC  CROP  P03 P03_c02.jpg scan_box=921,791,1297,984 size=700x359
2026-12-02 12:38:39 UTC  CROP  P04 P04_c01.jpg scan_box=276,1027,448,1149 size=700x497 on=G04
2026-12-02 12:38:40 UTC  CROP  P04 P04_c02.jpg scan_box=695,961,1185,1123 size=700x231
2026-12-02 12:38:40 UTC  CROP  P05 P05_c01.jpg scan_box=1046,1182,1333,1275 size=700x227
2026-12-02 12:38:40 UTC  CROP  P07 P07_c01.jpg scan_box=958,1279,1154,1379 size=700x357
2026-12-02 12:38:40 UTC  CROP  P09 P09_c01.jpg scan_box=635,1521,945,1643 size=700x275
2026-12-02 12:38:41 UTC  CROP  P10 P10_c01.jpg scan_box=605,1619,947,1713 size=700x192
2026-12-02 12:38:41 UTC  CROP  P11 P11_c01.jpg scan_box=590,1697,783,1777 size=700x290
2026-12-02 12:38:41 UTC  CROP  P12 P12_c01.jpg scan_box=546,1762,858,1942 size=700x404
2026-12-02 12:38:41 UTC  CROP  P12 P12_c02.jpg scan_box=803,1714,1119,1934 size=700x487
2026-12-02 12:38:42 UTC  CROP  P13 P13_c01.jpg scan_box=242,1930,431,2037 size=700x396
2026-12-02 12:38:42 UTC  CROP  P15 P15_c01.jpg scan_box=11,143,303,602 size=445x700
2026-12-02 12:41:05 UTC  CROP  P15 P15_c02.jpg scan_box=23,87,319,411 size=640x700
2026-12-02 12:41:47 UTC  READINGS  places=12 letters=23 seen_sha256=855a60950527def1871dc1499a6ce51ae4288817d00ed048b650af79e9f89eae
2026-12-02 12:43:06 UTC  CROP  P04 P04_c03.jpg scan_box=510,1002,609,1082 size=700x566
2026-12-02 12:43:06 UTC  CROP  X01 X01_c01.jpg scan_box=948,287,1466,439 size=700x205 on=page.jpg
2026-12-02 12:45:31 UTC  CROP  X02 X02_c01.jpg scan_box=689,410,970,537 size=700x316 on=G02
2026-12-02 12:45:31 UTC  CROP  X03 X03_c01.jpg scan_box=1193,1573,1356,1668 size=700x408 on=G05
2026-12-02 12:48:53 UTC  APPLY  places=12 changed=7 page_sha256=0efa23646d860c1d56a203481af62e415e0b3e8ca11e22f47ae06e1ee24f86d6 answers_sha256=b04f9d5f50f374410a84c68012c349c4dfd924e9378a2a941fa23dd08033550d unknown_commands=0
2026-12-02 12:48:54 UTC  DONE  all conditions hold
2026-12-02 12:50:39 UTC  APPLY  places=12 changed=7 page_sha256=0efa23646d860c1d56a203481af62e415e0b3e8ca11e22f47ae06e1ee24f86d6 answers_sha256=428ae53df5854b6451065d0fc6f10ee7b0b2aa3177b8ba89e2b358071a2c75c1 unknown_commands=0
2026-12-02 12:50:39 UTC  DONE  all conditions hold
2026-12-02 12:51:45 UTC  DONE  all conditions hold
```
