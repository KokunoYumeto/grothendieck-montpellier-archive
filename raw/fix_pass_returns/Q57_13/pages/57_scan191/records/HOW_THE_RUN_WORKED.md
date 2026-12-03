# How the run worked: Q57_13_57_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_13_57_191

Page: cote 57, scan 191. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:47 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=17
2026-12-03 15:25:00 UTC  CROP  P03 P03_c01.jpg scan_box=721,356,875,465 size=700x495
2026-12-03 15:25:00 UTC  CROP  P03 P03_c02.jpg scan_box=1031,351,1161,432 size=700x436
2026-12-03 15:25:00 UTC  CROP  P05 P05_c01.jpg scan_box=900,695,1167,788 size=700x244
2026-12-03 15:25:01 UTC  CROP  P07 P07_c01.jpg scan_box=502,1209,856,1275 size=700x131
2026-12-03 15:25:01 UTC  CROP  P07 P07_c02.jpg scan_box=869,1190,1236,1251 size=700x116
2026-12-03 15:25:01 UTC  CROP  P07 P07_c03.jpg scan_box=1248,1164,1670,1234 size=700x116
2026-12-03 15:25:01 UTC  CROP  P08 P08_c01.jpg scan_box=841,1241,1043,1347 size=700x367
2026-12-03 15:25:02 UTC  CROP  P09 P09_c01.jpg scan_box=730,1482,1217,1562 size=700x115
2026-12-03 15:25:02 UTC  CROP  P10 P10_c01.jpg scan_box=1410,1468,1624,1583 size=700x376
2026-12-03 15:25:02 UTC  CROP  P10 P10_c02.jpg scan_box=355,1657,481,1736 size=700x439
2026-12-03 15:25:03 UTC  CROP  P12 P12_c01.jpg scan_box=615,1757,997,1845 size=700x161
2026-12-03 15:25:03 UTC  CROP  P13 P13_c01.jpg scan_box=857,1859,1244,1949 size=700x163
2026-12-03 15:25:03 UTC  CROP  P14 P14_c01.jpg scan_box=580,1981,654,2050 size=700x653
2026-12-03 15:25:04 UTC  CROP  P15 P15_c01.jpg scan_box=1193,1943,1591,2043 size=700x176
2026-12-03 15:25:04 UTC  CROP  P16 P16_c01.jpg scan_box=957,2051,1223,2142 size=700x239
2026-12-03 15:25:04 UTC  CROP  P17 P17_c01.jpg scan_box=1394,2056,1642,2134 size=700x220
2026-12-03 15:25:04 UTC  CROP  P18 P18_c01.jpg scan_box=46,1323,383,1520 size=700x409 on=page.jpg
2026-12-03 15:26:21 UTC  READINGS  places=13 letters=25 seen_sha256=aec4406a5feef34445a656e5d9ef430971d4cd8ef5d264247e88a7637dde3be6
2026-12-03 15:27:34 UTC  CROP  P08 P08_c02.jpg scan_box=135,1427,205,1509 size=598x700 on=page.jpg
2026-12-03 15:27:34 UTC  CROP  P07 P07_c04.jpg scan_box=1160,1181,1239,1236 size=700x487
2026-12-03 15:27:34 UTC  CROP  P03 P03_c03.jpg scan_box=638,388,713,442 size=700x504
2026-12-03 15:29:13 UTC  APPLY  places=13 changed=9 page_sha256=0db1b7594203f89ed2e227c1358464ae5fce67d6b90c44877aab2203105be291 answers_sha256=63f2df90c5806378417af6a9575a441e4017532b31df037344fac939867206e4 unknown_commands=0
2026-12-03 15:29:13 UTC  DONE  all conditions hold
```
