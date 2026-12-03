# How the run worked: Q135_01_135_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_01_135_008

Page: cote 135, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 08:45:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:24:11 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=32
2026-12-03 08:25:46 UTC  CROP  P01 P01_c01.jpg scan_box=263,137,319,198 size=643x700
2026-12-03 08:25:46 UTC  CROP  P02 P02_c01.jpg scan_box=319,135,516,212 size=700x274
2026-12-03 08:25:46 UTC  CROP  P03 P03_c01.jpg scan_box=489,195,586,279 size=700x606
2026-12-03 08:25:46 UTC  CROP  P04 P04_c01.jpg scan_box=849,207,919,285 size=628x700
2026-12-03 08:25:47 UTC  CROP  P05 P05_c01.jpg scan_box=958,355,1100,421 size=700x325
2026-12-03 08:25:47 UTC  CROP  P05 P05_c02.jpg scan_box=1098,360,1272,419 size=700x237
2026-12-03 08:25:47 UTC  CROP  P05 P05_c03.jpg scan_box=1266,358,1464,424 size=700x233
2026-12-03 08:25:47 UTC  CROP  P11 P11_c01.jpg scan_box=1220,700,1290,777 size=636x700
2026-12-03 08:25:47 UTC  CROP  P11 P11_c02.jpg scan_box=1392,712,1592,825 size=700x396
2026-12-03 08:25:47 UTC  CROP  P12 P12_c01.jpg scan_box=852,850,1110,937 size=700x236
2026-12-03 08:25:48 UTC  CROP  P14 P14_c01.jpg scan_box=811,952,1210,1091 size=700x244
2026-12-03 08:25:48 UTC  CROP  P15 P15_c01.jpg scan_box=1246,1092,1350,1160 size=700x458
2026-12-03 08:25:48 UTC  CROP  P18 P18_c01.jpg scan_box=335,1400,667,1514 size=700x240
2026-12-03 08:25:48 UTC  CROP  P19 P19_c01.jpg scan_box=441,1496,822,1596 size=700x184
2026-12-03 08:25:48 UTC  CROP  P19 P19_c02.jpg scan_box=868,1497,1232,1597 size=700x192
2026-12-03 08:25:48 UTC  CROP  P19 P19_c03.jpg scan_box=1234,1501,1577,1596 size=700x194
2026-12-03 08:25:48 UTC  CROP  P20 P20_c01.jpg scan_box=172,1641,552,1718 size=700x142
2026-12-03 08:25:48 UTC  CROP  P23 P23_c01.jpg scan_box=1075,1771,1152,1849 size=691x700
2026-12-03 08:25:49 UTC  CROP  P25 P25_c01.jpg scan_box=1096,1968,1216,2080 size=700x653
2026-12-03 08:25:49 UTC  CROP  P26 P26_c01.jpg scan_box=648,1834,910,1910 size=700x203
2026-12-03 08:25:49 UTC  CROP  P27 P27_c01.jpg scan_box=740,1917,967,1979 size=700x191
2026-12-03 08:25:49 UTC  CROP  P30 P30_c01.jpg scan_box=1291,2077,1487,2153 size=700x271
2026-12-03 08:25:49 UTC  CROP  P32 P32_c01.jpg scan_box=1013,2222,1108,2294 size=700x531
2026-12-03 08:25:49 UTC  CROP  P33 P33_c01.jpg scan_box=43,1272,321,1576 size=640x700 on=G04
2026-12-03 08:27:14 UTC  READINGS  places=23 letters=43 seen_sha256=2c5bf22f94e88a0956226c9bbbd992eb48d2a228466237b229e6bcf49632e4e6
2026-12-03 08:28:33 UTC  CROP  P05 P05_c04.jpg scan_box=1238,416,1399,479 size=700x274
2026-12-03 08:28:33 UTC  CROP  P12 P12_c02.jpg scan_box=854,852,946,933 size=700x616
2026-12-03 08:28:33 UTC  CROP  P30 P30_c02.jpg scan_box=1260,1995,1373,2071 size=700x471
2026-12-03 08:31:00 UTC  APPLY-STOPPED  rows P25 and P26 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:31:27 UTC  APPLY  places=23 changed=9 page_sha256=d676ad6fa595e2ddf5d1d3b141b497cc59bd401cf916c87d820a5e1d8f82efa0 answers_sha256=e3ff46f64c8f7e7180d8f75081bf04840c63e1ffaefccd93f9f0a7f6d0c532ed unknown_commands=0
2026-12-03 08:31:27 UTC  DONE  all conditions hold
2026-12-03 08:45:12 UTC  DONE  all conditions hold
```
