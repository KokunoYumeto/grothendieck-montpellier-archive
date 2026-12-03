# How the run worked: Q64_16_64_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_16_64_027

Page: cote 64, scan 27. Written by tools/done.py from out/progress.log, 2026-12-03 16:19:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:49 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=33
2026-12-03 16:11:25 UTC  CROP  P07 P07_c01.jpg scan_box=703,289,909,390 size=700x343
2026-12-03 16:11:26 UTC  CROP  P08 P08_c01.jpg scan_box=781,420,1078,496 size=700x179
2026-12-03 16:11:26 UTC  CROP  P09 P09_c01.jpg scan_box=372,617,665,702 size=700x203
2026-12-03 16:11:26 UTC  CROP  P11 P11_c01.jpg scan_box=1518,646,1654,729 size=700x427
2026-12-03 16:11:26 UTC  CROP  P12 P12_c01.jpg scan_box=709,769,859,877 size=700x504
2026-12-03 16:11:27 UTC  CROP  P13 P13_c01.jpg scan_box=524,960,1050,1043 size=700x110
2026-12-03 16:11:27 UTC  CROP  P14 P14_c01.jpg scan_box=777,1040,876,1129 size=700x629
2026-12-03 16:11:27 UTC  CROP  P15 P15_c01.jpg scan_box=1512,1094,1654,1179 size=700x419
2026-12-03 16:11:27 UTC  CROP  P17 P17_c01.jpg scan_box=439,1302,631,1375 size=700x266
2026-12-03 16:11:28 UTC  CROP  P17 P17_c02.jpg scan_box=898,1290,1051,1372 size=700x375
2026-12-03 16:11:28 UTC  CROP  P18 P18_c01.jpg scan_box=657,1363,956,1436 size=700x171
2026-12-03 16:11:28 UTC  CROP  P19 P19_c01.jpg scan_box=859,1428,1161,1500 size=700x167
2026-12-03 16:11:28 UTC  CROP  P23 P23_c01.jpg scan_box=1342,1492,1619,1552 size=700x152
2026-12-03 16:11:29 UTC  CROP  P25 P25_c01.jpg scan_box=443,1640,575,1727 size=700x461
2026-12-03 16:11:29 UTC  CROP  P25 P25_c02.jpg scan_box=1051,1847,1471,1930 size=700x138
2026-12-03 16:11:29 UTC  CROP  P29 P29_c01.jpg scan_box=1468,2226,1578,2284 size=700x369
2026-12-03 16:11:29 UTC  CROP  P30 P30_c01.jpg scan_box=1143,2271,1254,2328 size=700x359
2026-12-03 16:11:30 UTC  CROP  P32 P32_c01.jpg scan_box=1123,2307,1215,2356 size=700x373
2026-12-03 16:11:30 UTC  CROP  P34 P34_c01.jpg scan_box=23,414,483,1113 size=461x700 on=page.jpg
2026-12-03 16:11:30 UTC  CROP  P35 P35_c01.jpg scan_box=7,774,351,1149 size=642x700 on=page.jpg
2026-12-03 16:12:25 UTC  CROP  P34 P34_c02.jpg scan_box=207,394,515,642 size=700x564 on=page.jpg
2026-12-03 16:12:25 UTC  CROP  P35 P35_c02.jpg scan_box=195,678,383,902 size=588x700 on=page.jpg
2026-12-03 16:13:33 UTC  READINGS  places=18 letters=36 seen_sha256=4e2dd9f439c02bfd02e1ee877a5b84a37033357bd75e81884739e09a88b7954f
2026-12-03 16:14:52 UTC  CROP  P35 P35_c03.jpg scan_box=1041,1834,1225,1922 size=700x335 on=G04
2026-12-03 16:14:53 UTC  CROP  P35 P35_c04.jpg scan_box=1351,1836,1478,1930 size=700x518 on=G04
2026-12-03 16:14:53 UTC  CROP  P34 P34_c03.jpg scan_box=222,853,365,963 size=700x538 on=M01
2026-12-03 16:14:53 UTC  CROP  X01 X01_c01.jpg scan_box=265,411,501,519 size=700x320 on=G01
2026-12-03 16:19:02 UTC  APPLY  places=18 changed=8 page_sha256=a4e931bf79c11c53f437521dac98b3c61a2253c06d77d70bbe38b34e12bea580 answers_sha256=112b32ef9207cb5aca1f8a9ec53d870b0d2da9c9b40f4fcd856ffcf12dae999f unknown_commands=0
2026-12-03 16:19:03 UTC  DONE  all conditions hold
```
