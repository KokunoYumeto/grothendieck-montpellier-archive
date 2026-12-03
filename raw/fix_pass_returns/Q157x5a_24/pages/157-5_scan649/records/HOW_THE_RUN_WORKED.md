# How the run worked: Q157x5a_24_157-5_649

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_24_157-5_649

Page: cote 157-5, scan 649. Written by tools/done.py from out/progress.log, 2026-12-03 17:32:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:25:14 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=15
2026-12-03 17:25:58 UTC  CROP  P01 P01_c01.jpg scan_box=1121,279,1228,361 size=700x536
2026-12-03 17:25:58 UTC  CROP  P02 P02_c01.jpg scan_box=492,395,601,479 size=700x539
2026-12-03 17:25:59 UTC  CROP  P03 P03_c01.jpg scan_box=1304,459,1554,544 size=700x238
2026-12-03 17:25:59 UTC  CROP  P04 P04_c01.jpg scan_box=1461,908,1618,995 size=700x388
2026-12-03 17:26:00 UTC  CROP  P04 P04_c02.jpg scan_box=301,1097,505,1177 size=700x275
2026-12-03 17:26:00 UTC  CROP  P07 P07_c01.jpg scan_box=1295,1113,1488,1205 size=700x334
2026-12-03 17:26:01 UTC  CROP  P08 P08_c01.jpg scan_box=621,1284,748,1364 size=700x441
2026-12-03 17:26:01 UTC  CROP  P11 P11_c01.jpg scan_box=736,1561,1033,1672 size=700x262
2026-12-03 17:26:02 UTC  CROP  P13 P13_c01.jpg scan_box=647,1789,883,1899 size=700x326
2026-12-03 17:28:01 UTC  READINGS  places=8 letters=8 seen_sha256=f54eb08c74a75d313da76cf7e185bc3ee5229690556756c177ea33f555413c2d
2026-12-03 17:29:38 UTC  CROP  P13 P13_c02.jpg scan_box=762,1797,845,1859 size=700x523
2026-12-03 17:29:39 UTC  CROP  X01 X01_c01.jpg scan_box=1222,530,1384,629 size=700x428 on=G01
2026-12-03 17:29:39 UTC  CROP  X02 X02_c01.jpg scan_box=567,2138,689,2266 size=667x700 on=G03
2026-12-03 17:29:40 UTC  CROP  X03 X03_c01.jpg scan_box=1458,1781,1668,1867 size=700x287 on=G03
2026-12-03 17:31:32 UTC  APPLY  places=8 changed=8 page_sha256=89e9d7fb4be511dad2f25e6af2884769b43ea53b03af79a72ce0fde6b47d6b71 answers_sha256=7ab4f3045456c3c4429fb3629ddff2ebb04c2e8e866639c76bcf08e445f7d372 unknown_commands=0
2026-12-03 17:31:32 UTC  DONE  all conditions hold
2026-12-03 17:32:17 UTC  DONE  all conditions hold
```
