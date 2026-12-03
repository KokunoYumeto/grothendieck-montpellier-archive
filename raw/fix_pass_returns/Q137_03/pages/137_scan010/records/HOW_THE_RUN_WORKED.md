# How the run worked: Q137_03_137_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_03_137_010

Page: cote 137, scan 10. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 2 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:30 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=21
2026-12-03 12:07:37 UTC  CROP  P01 P01_c01.jpg scan_box=398,40,1336,137 size=700x72 on=page.jpg
2026-12-03 12:07:37 UTC  CROP  P01 P01_c02.jpg scan_box=258,121,443,188 size=700x254 on=page.jpg
2026-12-03 12:07:37 UTC  CROP  P02 P02_c01.jpg scan_box=512,114,908,196 size=700x145 on=page.jpg
2026-12-03 12:07:37 UTC  CROP  P03 P03_c01.jpg scan_box=1033,110,1469,221 size=700x178 on=page.jpg
2026-12-03 12:07:37 UTC  CROP  P05 P05_c01.jpg scan_box=1088,247,1398,370 size=700x278 on=G01
2026-12-03 12:07:37 UTC  CROP  P06 P06_c01.jpg scan_box=830,451,1318,554 size=700x148
2026-12-03 12:07:38 UTC  CROP  P07 P07_c01.jpg scan_box=668,532,752,621 size=661x700
2026-12-03 12:07:38 UTC  CROP  P08 P08_c01.jpg scan_box=749,530,865,619 size=700x537
2026-12-03 12:07:38 UTC  CROP  P09 P09_c01.jpg scan_box=875,536,1083,642 size=700x357
2026-12-03 12:07:39 UTC  CROP  P10 P10_c01.jpg scan_box=1262,682,1502,794 size=700x327 on=page.jpg
2026-12-03 12:07:39 UTC  CROP  P11 P11_c01.jpg scan_box=359,798,804,876 size=700x123 on=G02
2026-12-03 12:07:39 UTC  CROP  P12 P12_c01.jpg scan_box=883,795,1335,860 size=700x101 on=G02
2026-12-03 12:07:39 UTC  CROP  P13 P13_c01.jpg scan_box=509,911,919,1033 size=700x208 on=page.jpg
2026-12-03 12:07:39 UTC  CROP  P13 P13_c02.jpg scan_box=546,1020,896,1194 size=700x348
2026-12-03 12:07:39 UTC  CROP  P13 P13_c03.jpg scan_box=944,915,1351,1203 size=700x495 on=page.jpg
2026-12-03 12:07:40 UTC  CROP  P14 P14_c01.jpg scan_box=483,1273,652,1351 size=700x323
2026-12-03 12:07:40 UTC  CROP  P15 P15_c01.jpg scan_box=729,1277,1006,1356 size=700x200
2026-12-03 12:07:40 UTC  CROP  P18 P18_c01.jpg scan_box=803,1518,893,1618 size=630x700
2026-12-03 12:07:40 UTC  CROP  P19 P19_c01.jpg scan_box=1071,1497,1441,1585 size=700x166
2026-12-03 12:07:40 UTC  CROP  P20 P20_c01.jpg scan_box=694,1612,966,1684 size=700x185
2026-12-03 12:07:40 UTC  CROP  P21 P21_c01.jpg scan_box=648,1929,1207,2032 size=700x129
2026-12-03 12:07:40 UTC  CROP  P22 P22_c01.jpg scan_box=22,346,303,517 size=700x426 on=page.jpg
2026-12-03 12:07:41 UTC  CROP  P24 P24_c01.jpg scan_box=11,2037,144,2222 size=503x700 on=page.jpg
2026-12-03 12:10:55 UTC  READINGS  places=20 letters=38 seen_sha256=7ac1a81dffa6e52d3e278633fada7a81c4b3dde9b346fc5262c2174c4ab22434
2026-12-03 12:12:59 UTC  CROP-REFUSED  P02 used=23 cap=23
2026-12-03 12:12:59 UTC  CROP-REFUSED  P01 used=23 cap=23
2026-12-03 12:14:38 UTC  APPLY  places=20 changed=12 page_sha256=a083d7aaeeb7ba923c1bda38509f05710b410e44f9071c2d724d9c00d17b6b44 answers_sha256=fadac3df1bded34283e60dff011c9bc736a6f26af7ffd4d4253fbe3ce51a9c54 unknown_commands=0
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```
