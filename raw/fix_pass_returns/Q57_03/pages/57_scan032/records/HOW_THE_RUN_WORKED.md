# How the run worked: Q57_03_57_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_03_57_032

Page: cote 57, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 18 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:20:07 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=44
2026-12-03 14:22:15 UTC  CROP  P03 P03_c01.jpg scan_box=446,239,525,307 size=700x603
2026-12-03 14:22:15 UTC  CROP  P06 P06_c01.jpg scan_box=401,420,593,528 size=700x394 on=G01
2026-12-03 14:22:15 UTC  CROP  P07 P07_c01.jpg scan_box=825,572,1382,671 size=700x124
2026-12-03 14:22:15 UTC  CROP  P09 P09_c01.jpg scan_box=588,858,1144,944 size=700x108
2026-12-03 14:22:16 UTC  CROP  P10 P10_c01.jpg scan_box=290,960,375,1027 size=700x552
2026-12-03 14:22:16 UTC  CROP  P11 P11_c01.jpg scan_box=858,958,1082,1052 size=700x294
2026-12-03 14:22:16 UTC  CROP  P14 P14_c01.jpg scan_box=1151,1043,1388,1122 size=700x233
2026-12-03 14:22:16 UTC  CROP  P15 P15_c01.jpg scan_box=518,1456,586,1519 size=700x649
2026-12-03 14:22:16 UTC  CROP  P16 P16_c01.jpg scan_box=576,1461,698,1524 size=700x361
2026-12-03 14:22:16 UTC  CROP  P17 P17_c01.jpg scan_box=887,1509,1190,1588 size=700x183
2026-12-03 14:22:17 UTC  CROP  P18 P18_c01.jpg scan_box=902,1569,1124,1641 size=700x227
2026-12-03 14:22:17 UTC  CROP  P19 P19_c01.jpg scan_box=1217,1572,1446,1648 size=700x232
2026-12-03 14:22:17 UTC  CROP  P20 P20_c01.jpg scan_box=1461,1575,1611,1643 size=700x317
2026-12-03 14:22:17 UTC  CROP  P23 P23_c01.jpg scan_box=1409,1632,1483,1708 size=682x700
2026-12-03 14:22:17 UTC  CROP  P24 P24_c01.jpg scan_box=535,1698,744,1766 size=700x228
2026-12-03 14:22:17 UTC  CROP  P25 P25_c01.jpg scan_box=736,1701,863,1764 size=700x347
2026-12-03 14:22:17 UTC  CROP  P29 P29_c01.jpg scan_box=747,1836,970,1901 size=700x204
2026-12-03 14:22:18 UTC  CROP  P30 P30_c01.jpg scan_box=1162,1833,1464,1910 size=700x178
2026-12-03 14:22:18 UTC  CROP  P33 P33_c01.jpg scan_box=1138,1978,1249,2048 size=700x441
2026-12-03 14:22:18 UTC  CROP  P34 P34_c01.jpg scan_box=1347,1983,1453,2044 size=700x403
2026-12-03 14:22:18 UTC  CROP  P36 P36_c01.jpg scan_box=744,2050,889,2114 size=700x309
2026-12-03 14:22:18 UTC  CROP  P42 P42_c01.jpg scan_box=1344,2071,1715,2170 size=700x187
2026-12-03 14:22:18 UTC  CROP  P43 P43_c01.jpg scan_box=958,2162,1089,2216 size=700x289
2026-12-03 14:22:19 UTC  CROP  P44 P44_c01.jpg scan_box=1073,2157,1718,2214 size=700x62
2026-12-03 14:22:19 UTC  CROP  P45 P45_c01.jpg scan_box=21,1739,334,2044 size=700x682 on=G05
2026-12-03 14:22:19 UTC  CROP  P46 P46_c01.jpg scan_box=16,2060,337,2215 size=700x338 on=G05
2026-12-03 14:23:48 UTC  CROP  P46 P46_c02.jpg scan_box=139,2019,333,2146 size=700x458 on=G05
2026-12-03 14:25:12 UTC  READINGS  places=27 letters=53 seen_sha256=5ec7def815b46e0e323d1c11ade7631e53c157f3d179912f12a80b63f5f3d8ba
2026-12-03 14:30:05 UTC  APPLY  places=27 changed=8 page_sha256=2fdd5dac22f2d6c2b4aaac898e7a3dbbc8afd82c46c659b6cb6642309b55d862 answers_sha256=02c6ee059711a330f3dc6aa79c7de1879b18a1a5c2fcba9638bffa7ed0a5d817 unknown_commands=0
2026-12-03 14:30:05 UTC  DONE  all conditions hold
2026-12-03 14:42:46 UTC  DONE  all conditions hold
2026-12-03 14:49:51 UTC  DONE  all conditions hold
```
