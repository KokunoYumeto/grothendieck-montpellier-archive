# How the run worked: Q157x1_33_157-1_167

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_33_157-1_167

Page: cote 157-1, scan 167. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:18:28 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=23
2026-12-03 15:19:06 UTC  CROP  P01 P01_c01.jpg scan_box=387,51,474,164 size=539x700
2026-12-03 15:19:07 UTC  CROP  P02 P02_c01.jpg scan_box=954,52,1495,138 size=700x111
2026-12-03 15:19:07 UTC  CROP  P06 P06_c01.jpg scan_box=250,482,425,577 size=700x380
2026-12-03 15:19:07 UTC  CROP  P09 P09_c01.jpg scan_box=710,618,876,711 size=700x392
2026-12-03 15:19:07 UTC  CROP  P10 P10_c01.jpg scan_box=266,773,1048,908 size=700x121
2026-12-03 15:19:08 UTC  CROP  P11 P11_c01.jpg scan_box=981,773,1265,889 size=700x286
2026-12-03 15:19:08 UTC  CROP  P12 P12_c01.jpg scan_box=591,1041,673,1124 size=692x700 on=G02
2026-12-03 15:19:08 UTC  CROP  P14 P14_c01.jpg scan_box=254,1129,900,1249 size=700x130
2026-12-03 15:19:09 UTC  CROP  P15 P15_c01.jpg scan_box=458,1261,1004,1407 size=700x187
2026-12-03 15:19:09 UTC  CROP  P17 P17_c01.jpg scan_box=630,1469,930,1563 size=700x219 on=G04
2026-12-03 15:19:09 UTC  CROP  P18 P18_c01.jpg scan_box=326,1558,864,1689 size=700x170 on=G04
2026-12-03 15:19:09 UTC  CROP  P19 P19_c01.jpg scan_box=311,1785,823,1924 size=700x190 on=G04
2026-12-03 15:19:10 UTC  CROP  P20 P20_c01.jpg scan_box=1294,1657,1632,1779 size=700x253 on=G04
2026-12-03 15:19:10 UTC  CROP  P22 P22_c01.jpg scan_box=678,2196,995,2297 size=700x223
2026-12-03 15:19:10 UTC  CROP  P23 P23_c01.jpg scan_box=693,2264,866,2332 size=700x275
2026-12-03 15:19:56 UTC  READINGS  places=15 letters=15 seen_sha256=3325f8bfa67c77a92a238a81fbfb450db5bfec0083fcdb6fbec79310796d5e76
2026-12-03 15:21:35 UTC  CROP  P20 P20_c02.jpg scan_box=865,1782,1455,1899 size=700x139 on=G04
2026-12-03 15:21:35 UTC  CROP  X02 X02_c01.jpg scan_box=299,1243,466,1326 size=700x348 on=G04
2026-12-03 15:21:36 UTC  CROP  X01 X01_c01.jpg scan_box=787,901,1006,984 size=700x265 on=G02
2026-12-03 15:21:36 UTC  CROP  X03 X03_c01.jpg scan_box=1421,2195,1664,2330 size=700x389 on=G04
2026-12-03 15:23:14 UTC  APPLY  places=15 changed=11 page_sha256=30c2208497c980a0b1e04fc2cff898b54f5e5647e56238f10075905c3c262368 answers_sha256=5e8f27ada836901552fe2879fedb920a9ce445f1fa9ff5836bd71cada0991018 unknown_commands=0
2026-12-03 15:23:14 UTC  DONE  all conditions hold
```
