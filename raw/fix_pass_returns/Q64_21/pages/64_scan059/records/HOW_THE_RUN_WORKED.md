# How the run worked: Q64_21_64_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_21_64_059

Page: cote 64, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:55 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-03 15:12:10 UTC  CROP  P02 P02_c01.jpg scan_box=974,211,1447,346 size=700x200
2026-12-03 15:12:10 UTC  CROP  P02 P02_c02.jpg scan_box=266,258,730,351 size=700x140
2026-12-03 15:12:10 UTC  CROP  P08 P08_c01.jpg scan_box=519,622,864,729 size=700x217
2026-12-03 15:12:11 UTC  CROP  P09 P09_c01.jpg scan_box=1148,805,1615,899 size=700x141
2026-12-03 15:12:11 UTC  CROP  P11 P11_c01.jpg scan_box=636,1065,993,1246 size=700x355
2026-12-03 15:12:11 UTC  CROP  P11 P11_c02.jpg scan_box=628,1215,950,1331 size=700x252
2026-12-03 15:12:11 UTC  CROP  P12 P12_c01.jpg scan_box=566,1461,941,1544 size=700x155
2026-12-03 15:12:12 UTC  CROP  P14 P14_c01.jpg scan_box=1115,1622,1526,1726 size=700x177
2026-12-03 15:12:12 UTC  CROP  P15 P15_c01.jpg scan_box=929,1735,1161,1831 size=700x290
2026-12-03 15:12:12 UTC  CROP  P16 P16_c01.jpg scan_box=233,1921,573,2016 size=700x196
2026-12-03 15:12:13 UTC  CROP  P17 P17_c01.jpg scan_box=706,1798,1232,1908 size=700x146
2026-12-03 15:12:13 UTC  CROP  P18 P18_c01.jpg scan_box=996,1838,1311,1911 size=700x162
2026-12-03 15:12:13 UTC  CROP  P19 P19_c01.jpg scan_box=220,2037,355,2103 size=700x342
2026-12-03 15:12:13 UTC  CROP  P20 P20_c01.jpg scan_box=749,2043,1059,2156 size=700x255
2026-12-03 15:12:14 UTC  CROP  P21 P21_c01.jpg scan_box=659,2245,935,2332 size=700x221
2026-12-03 15:12:14 UTC  CROP  X01 X01_c01.jpg scan_box=876,393,958,469 size=700x649 on=G01
2026-12-03 15:13:43 UTC  READINGS  places=14 letters=28 seen_sha256=2a8e7f6ab1fc95e41502d01fad5b943b35541e27381f358d88041e55db25229c
2026-12-03 15:14:31 UTC  CROP  P02 P02_c03.jpg scan_box=255,340,397,418 size=700x385
2026-12-03 15:14:31 UTC  CROP  X02 X02_c01.jpg scan_box=486,19,837,120 size=700x201 on=G01
2026-12-03 15:16:21 UTC  APPLY  places=14 changed=7 page_sha256=39d59258ca5c89a443e981f7bcd4d0e81755b27bd279e51ecc7f17ed79e4b9bd answers_sha256=1d8ab23e1325615ee696d911bebee9b2e5b4f67e3e8bb5f78d4793809a5827f1 unknown_commands=0
2026-12-03 15:16:21 UTC  DONE  all conditions hold
2026-12-03 15:25:45 UTC  DONE  all conditions hold
```
