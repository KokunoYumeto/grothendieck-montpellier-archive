# How the run worked: Q14_16_14_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_16_14_116

Page: cote 14, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 08:47:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:35:51 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=15
2026-12-03 08:36:49 UTC  CROP  P02 P02_c01.jpg scan_box=557,21,839,133 size=700x278
2026-12-03 08:36:49 UTC  CROP  P03 P03_c01.jpg scan_box=907,58,1218,126 size=700x153
2026-12-03 08:36:49 UTC  CROP  P04 P04_c01.jpg scan_box=437,202,514,280 size=691x700
2026-12-03 08:36:49 UTC  CROP  P06 P06_c01.jpg scan_box=673,200,755,281 size=700x691
2026-12-03 08:36:49 UTC  CROP  P08 P08_c01.jpg scan_box=1021,207,1104,278 size=700x599
2026-12-03 08:36:50 UTC  CROP  P09 P09_c01.jpg scan_box=440,303,525,380 size=700x634
2026-12-03 08:36:50 UTC  CROP  P12 P12_c01.jpg scan_box=600,307,696,373 size=700x481
2026-12-03 08:36:50 UTC  CROP  P13 P13_c01.jpg scan_box=698,308,775,384 size=700x691
2026-12-03 08:36:50 UTC  CROP  P15 P15_c01.jpg scan_box=721,396,963,468 size=700x208
2026-12-03 08:36:50 UTC  CROP  P16 P16_c01.jpg scan_box=406,685,816,772 size=700x149
2026-12-03 08:36:50 UTC  CROP  P16 P16_c02.jpg scan_box=417,856,832,952 size=700x162
2026-12-03 08:36:51 UTC  CROP  P16 P16_c03.jpg scan_box=463,969,872,1218 size=700x426
2026-12-03 08:36:51 UTC  CROP  P16 P16_c04.jpg scan_box=1080,714,1617,845 size=700x171
2026-12-03 08:36:51 UTC  CROP  P16 P16_c05.jpg scan_box=1100,1026,1659,1285 size=700x324
2026-12-03 08:36:51 UTC  CROP  P16 P16_c06.jpg scan_box=438,1523,929,1846 size=700x460
2026-12-03 08:36:51 UTC  CROP  P16 P16_c07.jpg scan_box=962,1230,1391,1508 size=700x454
2026-12-03 08:36:51 UTC  CROP  P17 P17_c01.jpg scan_box=733,1903,934,1986 size=700x289
2026-12-03 08:36:51 UTC  CROP  P18 P18_c01.jpg scan_box=1453,187,1663,302 size=700x383 on=G01
2026-12-03 08:36:52 UTC  CROP  P20 P20_c01.jpg scan_box=1309,855,1650,1003 size=700x304 on=G02
2026-12-03 08:36:52 UTC  CROP  P21 P21_c01.jpg scan_box=1406,1630,1670,1864 size=700x620 on=G02
2026-12-03 08:37:55 UTC  READINGS  places=20 letters=40 seen_sha256=4935bf772c3f277e7fb2fdf8f5ea0a507d589b09832e7c68bf2b8305b322ba23
2026-12-03 08:38:35 UTC  CROP  P16 P16_c08.jpg scan_box=1391,745,1624,836 size=700x273
2026-12-03 08:38:35 UTC  CROP  X01 X01_c01.jpg scan_box=1043,65,1216,125 size=700x243 on=G01
2026-12-03 08:40:59 UTC  APPLY  places=20 changed=5 page_sha256=a96f3c4fe3c18b22e1d54ee364598f57500176e9b4301ca4a2fc84ad6996b55a answers_sha256=7efb97786d06200470638aca9e9353503e73d59a764ea03b4a39965fcaeefa03 unknown_commands=0
2026-12-03 08:40:59 UTC  DONE  all conditions hold
2026-12-03 08:47:09 UTC  DONE  all conditions hold
```
