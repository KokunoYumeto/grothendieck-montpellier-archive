# How the run worked: Q25_05_25_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_05_25_018

Page: cote 25, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:24 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=36
2026-12-03 18:21:07 UTC  CROP  P01 P01_c01.jpg scan_box=1140,206,1185,267 size=516x700
2026-12-03 18:21:07 UTC  CROP  P02 P02_c01.jpg scan_box=1185,205,1228,265 size=502x700
2026-12-03 18:21:07 UTC  CROP  P03 P03_c01.jpg scan_box=351,350,400,414 size=536x700
2026-12-03 18:21:07 UTC  CROP  P04 P04_c01.jpg scan_box=396,348,442,412 size=503x700
2026-12-03 18:21:07 UTC  CROP  P17 P17_c01.jpg scan_box=990,1062,1276,1157 size=700x233
2026-12-03 18:21:07 UTC  CROP  P22 P22_c01.jpg scan_box=1401,1464,1472,1541 size=645x700
2026-12-03 18:21:08 UTC  CROP  P23 P23_c01.jpg scan_box=304,1539,389,1610 size=700x585
2026-12-03 18:21:08 UTC  CROP  P24 P24_c01.jpg scan_box=1502,1535,1640,1605 size=700x355
2026-12-03 18:21:08 UTC  CROP  P25 P25_c01.jpg scan_box=1600,1545,1657,1608 size=633x700
2026-12-03 18:21:08 UTC  CROP  P28 P28_c01.jpg scan_box=468,1912,548,1986 size=700x648
2026-12-03 18:21:08 UTC  CROP  P31 P31_c01.jpg scan_box=1408,1973,1525,2050 size=700x461
2026-12-03 18:21:08 UTC  CROP  P36 P36_c01.jpg scan_box=1567,2049,1637,2111 size=700x620
2026-12-03 18:22:17 UTC  READINGS  places=12 letters=12 seen_sha256=0664a3c404a072235de8cd2457bf2e743a61c7b0b830274a5fc7842d30d23a6c
2026-12-03 18:23:11 UTC  CROP  P24 P24_c02.jpg scan_box=1068,1546,1206,1602 size=700x284 on=G06
2026-12-03 18:23:57 UTC  CROP  X01 X01_c01.jpg scan_box=240,1246,305,1327 size=562x700 on=G05
2026-12-03 18:23:58 UTC  CROP  X02 X02_c01.jpg scan_box=1505,1616,1569,1700 size=533x700 on=G06
2026-12-03 18:23:58 UTC  CROP  X03 X03_c01.jpg scan_box=575,1683,693,1767 size=700x498 on=G06
2026-12-03 18:23:58 UTC  CROP  X04 X04_c01.jpg scan_box=672,2052,755,2134 size=700x692 on=G07
2026-12-03 18:23:58 UTC  CROP  X05 X05_c01.jpg scan_box=820,2053,884,2134 size=553x700 on=G07
2026-12-03 18:23:58 UTC  CROP  X06 X06_c01.jpg scan_box=1508,2052,1593,2125 size=700x601 on=G07
2026-12-03 18:23:59 UTC  CROP  X07 X07_c01.jpg scan_box=228,554,327,643 size=700x629 on=G02
2026-12-03 18:23:59 UTC  CROP  X08 X08_c01.jpg scan_box=496,1170,622,1235 size=700x361 on=page.jpg
2026-12-03 18:25:04 UTC  APPLY  places=12 changed=17 page_sha256=7df85b940ae94f31860db30660db8f1180e1c2b58de19c3df9c82625d128a268 answers_sha256=b50d536fb21836dcfe924d2c4705c89f9b532f2bb976e556cee41146654a0a21 unknown_commands=0
2026-12-03 18:25:04 UTC  DONE  all conditions hold
```
