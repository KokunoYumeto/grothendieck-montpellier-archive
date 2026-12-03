# How the run worked: Q154_03_154_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_03_154_056

Page: cote 154, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 08:24:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: P22 (none (G03 x0.48)).

## The log

```
2026-12-03 08:16:52 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=26
2026-12-03 08:18:43 UTC  CROP  P01 P01_c01.jpg scan_box=378,187,747,394 size=700x393 on=G02
2026-12-03 08:18:43 UTC  CROP  P02 P02_c01.jpg scan_box=723,225,920,406 size=700x643 on=G01
2026-12-03 08:18:44 UTC  CROP  P03 P03_c01.jpg scan_box=500,417,801,593 size=700x409 on=G02
2026-12-03 08:18:44 UTC  CROP  P07 P07_c01.jpg scan_box=127,632,921,992 size=700x317 on=G03
2026-12-03 08:18:44 UTC  CROP  P08 P08_c01.jpg scan_box=231,998,882,1199 size=700x216 on=G03
2026-12-03 08:18:44 UTC  CROP  P09 P09_c01.jpg scan_box=319,1061,785,1220 size=700x239 on=G03
2026-12-03 08:18:44 UTC  CROP  P10 P10_c01.jpg scan_box=68,1266,637,1417 size=700x186
2026-12-03 08:18:44 UTC  CROP  P11 P11_c01.jpg scan_box=636,1385,859,1482 size=700x304
2026-12-03 08:18:44 UTC  CROP  P12 P12_c01.jpg scan_box=277,1493,567,1631 size=700x333 on=G04
2026-12-03 08:18:45 UTC  CROP  P13 P13_c01.jpg scan_box=223,1580,756,1705 size=700x164 on=G04
2026-12-03 08:18:45 UTC  CROP  P14 P14_c01.jpg scan_box=826,1685,1280,1931 size=700x379 on=G04
2026-12-03 08:18:45 UTC  CROP  P17 P17_c01.jpg scan_box=1074,1918,1603,2071 size=700x202 on=G05
2026-12-03 08:18:45 UTC  CROP  P18 P18_c01.jpg scan_box=1205,672,1494,1049 size=537x700 on=G03
2026-12-03 08:18:45 UTC  CROP  P19 P19_c01.jpg scan_box=1950,215,2407,352 size=700x210 on=G01
2026-12-03 08:18:45 UTC  CROP  P20 P20_c01.jpg scan_box=1899,344,2551,669 size=700x349 on=G02
2026-12-03 08:19:13 UTC  CROP  P04 P04_c01.jpg scan_box=1046,321,1109,380 size=700x656 on=G02
2026-12-03 08:19:13 UTC  CROP  P05 P05_c01.jpg scan_box=1033,523,1119,588 size=700x529 on=G02
2026-12-03 08:19:13 UTC  CROP  P21 P21_c01.jpg scan_box=1807,747,1914,842 size=700x621 on=G03
2026-12-03 08:19:13 UTC  CROP  P23 P23_c01.jpg scan_box=2361,890,2602,1114 size=700x651 on=G03
2026-12-03 08:19:14 UTC  CROP  P24 P24_c01.jpg scan_box=2583,919,2926,1106 size=700x382 on=page.jpg
2026-12-03 08:19:14 UTC  CROP  P25 P25_c01.jpg scan_box=1895,1092,2288,1206 size=700x203 on=G03
2026-12-03 08:19:14 UTC  CROP  P26 P26_c01.jpg scan_box=1426,1391,1760,1596 size=700x430 on=G04
2026-12-03 08:19:14 UTC  CROP  P26 P26_c02.jpg scan_box=1660,1339,2615,1641 size=700x221 on=page.jpg
2026-12-03 08:19:14 UTC  CROP  P27 P27_c01.jpg scan_box=1451,1619,1869,1863 size=700x409 on=G04
2026-12-03 08:19:14 UTC  CROP  P27 P27_c02.jpg scan_box=1923,1680,2730,1865 size=700x160 on=G04
2026-12-03 08:19:14 UTC  CROP  P28 P28_c01.jpg scan_box=1918,1912,2694,2097 size=700x167 on=G04
2026-12-03 08:19:15 UTC  CROP  P29 P29_c01.jpg scan_box=1476,2069,2057,2212 size=700x172 on=G05
2026-12-03 08:20:12 UTC  READINGS  places=26 letters=52 seen_sha256=f33a8645add718e1de478d50daebbca9200228b3903a4005d4c59729b936c3b5
2026-12-03 08:21:29 UTC  CROP  P08 P08_c02.jpg scan_box=120,1007,342,1128 size=700x382 on=G03
2026-12-03 08:21:30 UTC  CROP  P12 P12_c02.jpg scan_box=110,1530,221,1693 size=477x700 on=G04
2026-12-03 08:21:30 UTC  CROP  P18 P18_c02.jpg scan_box=1287,109,1529,419 size=546x700 on=G01
2026-12-03 08:21:30 UTC  CROP  P18 P18_c03.jpg scan_box=1280,505,1488,590 size=700x286 on=G02
2026-12-03 08:21:30 UTC  CROP  P24 P24_c02.jpg scan_box=2702,1017,2843,1153 size=700x675 on=page.jpg
2026-12-03 08:21:30 UTC  CROP  P29 P29_c02.jpg scan_box=1476,2092,1818,2204 size=700x229 on=G05
2026-12-03 08:24:42 UTC  APPLY  places=26 changed=14 page_sha256=b09d07f4cea66fd3f7316f7eb48d94fe7e44258285d500c72be3053afb77c549 answers_sha256=e6c19cbcd3b58716267fa97c898b062a253ed64952eb319af861f08d1b4ead96 unknown_commands=0
2026-12-03 08:24:42 UTC  DONE  all conditions hold
```
