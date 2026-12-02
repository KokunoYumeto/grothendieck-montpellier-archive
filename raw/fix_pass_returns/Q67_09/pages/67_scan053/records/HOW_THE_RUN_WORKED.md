# How the run worked: Q67_09_67_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_09_67_053

Page: cote 67, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 4 |

Changed without a close-up: P24 (none (G05 x0.52)).

## The log

```
2026-12-02 11:54:04 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=24
2026-12-02 11:55:44 UTC  CROP  P01 P01_c01.jpg scan_box=1557,77,2234,285 size=700x215
2026-12-02 11:55:44 UTC  CROP  P01 P01_c02.jpg scan_box=1715,283,2234,397 size=700x154
2026-12-02 11:55:45 UTC  CROP  P01 P01_c03.jpg scan_box=1404,394,2149,658 size=700x248
2026-12-02 11:55:45 UTC  CROP  P02 P02_c01.jpg scan_box=426,497,1234,640 size=700x124
2026-12-02 11:55:45 UTC  CROP  P03 P03_c01.jpg scan_box=426,836,1142,946 size=700x108
2026-12-02 11:55:45 UTC  CROP  P06 P06_c01.jpg scan_box=1094,930,1448,1074 size=700x285
2026-12-02 11:55:46 UTC  CROP  P07 P07_c01.jpg scan_box=1419,946,1590,1052 size=700x434
2026-12-02 11:55:46 UTC  CROP  P08 P08_c01.jpg scan_box=1577,941,1840,1062 size=700x322
2026-12-02 11:55:46 UTC  CROP  P13 P13_c01.jpg scan_box=1100,1361,1942,1473 size=700x93
2026-12-02 11:55:46 UTC  CROP  P13 P13_c02.jpg scan_box=422,1509,1370,1631 size=700x90
2026-12-02 11:55:46 UTC  CROP  P13 P13_c03.jpg scan_box=711,1615,1227,1737 size=700x166
2026-12-02 11:55:47 UTC  CROP  P14 P14_c01.jpg scan_box=1389,1756,1812,1875 size=700x197
2026-12-02 11:55:47 UTC  CROP  P16 P16_c01.jpg scan_box=1610,1846,1918,2040 size=700x441
2026-12-02 11:55:47 UTC  CROP  P19 P19_c01.jpg scan_box=996,2032,1106,2100 size=700x433
2026-12-02 11:55:47 UTC  CROP  P20 P20_c01.jpg scan_box=1107,2021,1365,2150 size=700x350
2026-12-02 11:55:48 UTC  CROP  P23 P23_c01.jpg scan_box=472,2168,614,2253 size=700x419
2026-12-02 11:55:48 UTC  CROP  P25 P25_c01.jpg scan_box=6,21,251,460 size=391x700 on=G01
2026-12-02 11:55:48 UTC  CROP  P26 P26_c01.jpg scan_box=13,813,314,1032 size=700x509 on=G02
2026-12-02 11:55:48 UTC  CROP  P27 P27_c01.jpg scan_box=1454,654,2190,872 size=700x207 on=G02
2026-12-02 11:56:59 UTC  READINGS  places=20 letters=37 seen_sha256=236154f53c700a8d15ac9e98edc98b6f7190075178e681deebad538f049404ac
2026-12-02 11:58:14 UTC  CROP  P13 P13_c04.jpg scan_box=1876,1515,2226,1633 size=700x236
2026-12-02 11:58:14 UTC  CROP  P26 P26_c02.jpg scan_box=1302,660,2191,886 size=700x178 on=G02
2026-12-02 11:58:14 UTC  CROP  P27 P27_c02.jpg scan_box=10,785,344,1046 size=700x547 on=page.jpg
2026-12-02 12:00:33 UTC  CROP  X01 X01_c01.jpg scan_box=974,1133,1195,1248 size=700x364 on=G03
2026-12-02 12:02:33 UTC  APPLY  places=20 changed=11 page_sha256=86ca6132ed39e7cff5113e4c06c87d1e11d40830dd9f7361fa5c35d183feef8c answers_sha256=d01e65125cc9c7846de902a95344e65d0db383811b3706ba7e6712371a34d670 unknown_commands=1
2026-12-02 12:02:33 UTC  DONE  all conditions hold
2026-12-02 12:03:25 UTC  APPLY  places=20 changed=11 page_sha256=8b30f0158747c6b5ca70654e70ca44d56234542830863a64a4fb5539352a9eb0 answers_sha256=5a6ce2e9dda77a1d36b56bdd0210e882b0372f3929f4540f3d32550459255d61 unknown_commands=0
2026-12-02 12:03:26 UTC  DONE  all conditions hold
2026-12-02 12:07:40 UTC  APPLY  places=20 changed=11 page_sha256=c0bb2ea0c08d54888471609c30f751b504a97c2ec27b6519f9306c1a2c97f66e answers_sha256=28bd20a4e898e1e7c2d08df4ecd1dab1f7ecb3d0e9b6a01eda41e2db9198c425 unknown_commands=0
2026-12-02 12:07:40 UTC  DONE  all conditions hold
2026-12-02 12:14:42 UTC  DONE  all conditions hold
```
