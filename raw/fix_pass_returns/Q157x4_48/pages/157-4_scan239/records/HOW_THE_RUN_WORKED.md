# How the run worked: Q157x4_48_157-4_239

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_48_157-4_239

Page: cote 157-4, scan 239. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:58 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 15:18:55 UTC  CROP  P01 P01_c01.jpg scan_box=237,134,289,177 size=700x579
2026-12-03 15:18:55 UTC  CROP  P04 P04_c01.jpg scan_box=249,323,427,395 size=700x283
2026-12-03 15:18:56 UTC  CROP  P08 P08_c01.jpg scan_box=1261,574,1342,699 size=454x700
2026-12-03 15:18:56 UTC  CROP  P09 P09_c01.jpg scan_box=687,690,1335,828 size=700x149
2026-12-03 15:18:56 UTC  CROP  P14 P14_c01.jpg scan_box=648,1107,1205,1248 size=700x177
2026-12-03 15:18:56 UTC  CROP  P15 P15_c01.jpg scan_box=272,1234,521,1354 size=700x337
2026-12-03 15:18:57 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1069,1668,1248 size=700x398
2026-12-03 15:18:57 UTC  CROP  P17 P17_c01.jpg scan_box=280,1323,731,1459 size=700x211
2026-12-03 15:18:57 UTC  CROP  P18 P18_c01.jpg scan_box=274,1556,436,1671 size=700x497 on=G02
2026-12-03 15:18:57 UTC  CROP  P19 P19_c01.jpg scan_box=196,1876,355,1987 size=700x489
2026-12-03 15:18:57 UTC  CROP  P19 P19_c02.jpg scan_box=1276,2165,1534,2345 size=700x488
2026-12-03 15:20:18 UTC  READINGS  places=10 letters=10 seen_sha256=e22b3d034bdc1db9062481e29b07a230510ea4f57ccaf6f5cd1928b248b5a995
2026-12-03 15:21:30 UTC  CROP  P19 P19_c03.jpg scan_box=1057,1910,1223,2128 size=533x700
2026-12-03 15:21:30 UTC  CROP  P19 P19_c04.jpg scan_box=1100,765,1257,862 size=700x432 on=G02
2026-12-03 15:23:34 UTC  APPLY  places=10 changed=7 page_sha256=dbdef3cee311b5bf704c77bef6c12c368585378e670be51007e72b108627ab76 answers_sha256=c418ef8254995b192ff95d11209ebc5ef7b509f89fc597cda222ed1a489f7bcc unknown_commands=1
2026-12-03 15:23:34 UTC  DONE  all conditions hold
```
