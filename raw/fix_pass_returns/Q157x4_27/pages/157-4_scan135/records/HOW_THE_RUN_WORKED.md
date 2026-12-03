# How the run worked: Q157x4_27_157-4_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_27_157-4_135

Page: cote 157-4, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P22 (none (G03 x0.63)).

## The log

```
2026-12-03 20:11:54 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=23
2026-12-03 20:12:05 UTC  CROP  P01 P01_c01.jpg scan_box=812,81,927,146 size=700x396
2026-12-03 20:12:05 UTC  CROP  P04 P04_c01.jpg scan_box=1183,497,1471,609 size=700x272
2026-12-03 20:12:05 UTC  CROP  P05 P05_c01.jpg scan_box=1044,686,1541,768 size=700x115
2026-12-03 20:12:05 UTC  CROP  P05 P05_c02.jpg scan_box=500,820,797,952 size=700x311
2026-12-03 20:12:05 UTC  CROP  P05 P05_c03.jpg scan_box=1187,767,1514,889 size=700x261
2026-12-03 20:12:05 UTC  CROP  P06 P06_c01.jpg scan_box=1009,888,1108,978 size=700x636
2026-12-03 20:12:05 UTC  CROP  P07 P07_c01.jpg scan_box=1398,881,1488,970 size=700x692
2026-12-03 20:12:05 UTC  CROP  P09 P09_c01.jpg scan_box=916,1080,1225,1194 size=700x258
2026-12-03 20:12:06 UTC  CROP  P09 P09_c02.jpg scan_box=1228,1068,1645,1185 size=700x196
2026-12-03 20:12:14 UTC  CROP  P09 P09_c03.jpg scan_box=1079,1020,1379,1139 size=700x278
2026-12-03 20:12:14 UTC  CROP  P10 P10_c01.jpg scan_box=232,1386,696,1574 size=700x284
2026-12-03 20:12:14 UTC  CROP  P11 P11_c01.jpg scan_box=250,1464,928,1664 size=700x206
2026-12-03 20:12:14 UTC  CROP  P11 P11_c02.jpg scan_box=913,1361,1634,1568 size=700x201
2026-12-03 20:12:14 UTC  CROP  P16 P16_c01.jpg scan_box=1054,1770,1418,1872 size=700x196
2026-12-03 20:12:15 UTC  CROP  P18 P18_c01.jpg scan_box=1029,1829,1422,1998 size=700x301
2026-12-03 20:12:15 UTC  CROP  P19 P19_c01.jpg scan_box=1293,1853,1485,1928 size=700x273
2026-12-03 20:12:15 UTC  CROP  P23 P23_c01.jpg scan_box=1178,2194,1666,2310 size=700x166
2026-12-03 20:12:35 UTC  READINGS  places=13 letters=13 seen_sha256=484297c78c884c17cc8d819c67cafc25ddc598d044c2c6567139451e571dfc5f
2026-12-03 20:13:03 UTC  APPLY  places=13 changed=9 page_sha256=a21e78c8126501cad53fbaa8bbc1d0ee9175ac2ab8e47b0ad06caf35020386f9 answers_sha256=f6c51a5661d7b12c88841e394ba9995d23be6276e98435b838db9a5a0ad5db85 unknown_commands=0
2026-12-03 20:13:03 UTC  DONE  all conditions hold
2026-12-03 20:17:58 UTC  DONE  all conditions hold
```
