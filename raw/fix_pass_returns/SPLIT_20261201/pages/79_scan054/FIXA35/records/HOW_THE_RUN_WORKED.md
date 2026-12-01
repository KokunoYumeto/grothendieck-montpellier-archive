# How the run worked: FIXA35_79_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_054

Page: cote 79, scan 54. Written by tools/done.py from out/progress.log, 2026-12-01 15:36:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:08:06 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=0
2026-12-01 11:08:39 UTC  CROP  P01 P01_c01.jpg scan_box=311,238,884,392 size=700x188
2026-12-01 11:08:40 UTC  CROP  P02 P02_c01.jpg scan_box=286,683,517,761 size=700x236
2026-12-01 11:08:40 UTC  CROP  P03 P03_c01.jpg scan_box=548,916,1007,1022 size=700x162 on=G04
2026-12-01 11:08:40 UTC  CROP  P03 P03_c02.jpg scan_box=1051,893,1567,1069 size=700x239 on=G04
2026-12-01 11:08:40 UTC  CROP  P04 P04_c01.jpg scan_box=283,1192,1161,1373 size=700x144
2026-12-01 11:08:40 UTC  CROP  P06 P06_c01.jpg scan_box=927,1403,1505,1685 size=700x342
2026-12-01 11:08:40 UTC  CROP  P08 P08_c01.jpg scan_box=523,1925,1033,2043 size=700x162
2026-12-01 11:08:40 UTC  CROP  P09 P09_c01.jpg scan_box=1129,1904,1451,1995 size=700x198
2026-12-01 11:08:40 UTC  CROP  P10 P10_c01.jpg scan_box=691,2053,876,2133 size=700x303
2026-12-01 11:08:40 UTC  CROP  P11 P11_c01.jpg scan_box=962,2012,1173,2096 size=700x279
2026-12-01 11:08:40 UTC  CROP  P12 P12_c01.jpg scan_box=1155,2095,1437,2194 size=700x246
2026-12-01 11:08:40 UTC  CROP  P12 P12_c02.jpg scan_box=1448,2081,1663,2187 size=700x345
2026-12-01 11:09:53 UTC  READINGS  places=12 letters=19 seen_sha256=d846309f2636d6bfb19b5e3a097c7b21d4e86e66b8003c28808d6b9082e619ef
2026-12-01 15:05:44 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 15:06:30 UTC  READINGS  places=8 letters=12 seen_sha256=7470c277766fb888e3020bd7ea4e7282784bec69ee862aff022eda58262c36b0
2026-12-01 15:06:40 UTC  CROP  P03 P03_c03.jpg scan_box=1163,974,1331,1066 size=700x383
2026-12-01 15:06:40 UTC  CROP  P03 P03_c04.jpg scan_box=1045,858,1186,956 size=700x487
2026-12-01 15:06:40 UTC  CROP  P08 P08_c02.jpg scan_box=669,1974,780,2033 size=700x372
2026-12-01 15:06:40 UTC  CROP  P12 P12_c03.jpg scan_box=1461,2085,1598,2188 size=700x526
2026-12-01 15:07:31 UTC  APPLY  places=8 changed=3 page_sha256=6f9d86c4f41a39e80b9212c3da99e665f2fe032701fac59e13a9ec81070f30ed answers_sha256=bad672a7bb96d5a98e01c7fa1bc5a5c07dcc930e513e972ae84fe95d94781114 unknown_commands=0
2026-12-01 15:07:32 UTC  DONE  all conditions hold
2026-12-01 15:36:59 UTC  DONE  all conditions hold
```
