# How the run worked: FIXA16_43_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_201

Page: cote 43, scan 201. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:08:45 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 11:09:19 UTC  CROP  P01 P01_c01.jpg scan_box=632,53,1270,162 size=700x120
2026-12-01 11:09:19 UTC  CROP  P01 P01_c02.jpg scan_box=1283,107,1580,289 size=700x429
2026-12-01 11:09:20 UTC  CROP  P01 P01_c03.jpg scan_box=326,266,766,386 size=700x191
2026-12-01 11:09:20 UTC  CROP  P01 P01_c04.jpg scan_box=605,369,1251,480 size=700x120
2026-12-01 11:09:21 UTC  CROP  P01 P01_c05.jpg scan_box=1425,323,1681,603 size=640x700
2026-12-01 11:09:21 UTC  CROP  P01 P01_c06.jpg scan_box=1345,627,1674,855 size=700x485
2026-12-01 11:09:21 UTC  CROP  P02 P02_c01.jpg scan_box=132,638,486,763 size=700x247
2026-12-01 11:09:37 UTC  CROP  P02 P02_c02.jpg scan_box=474,582,801,791 size=700x447
2026-12-01 11:09:38 UTC  CROP  P02 P02_c03.jpg scan_box=471,761,773,918 size=700x364
2026-12-01 11:09:38 UTC  CROP  P03 P03_c01.jpg scan_box=742,1206,1119,1315 size=700x202
2026-12-01 11:09:38 UTC  CROP  P04 P04_c01.jpg scan_box=1164,1246,1367,1344 size=700x338
2026-12-01 11:09:39 UTC  CROP  P05 P05_c01.jpg scan_box=1206,1333,1493,1410 size=700x188
2026-12-01 11:09:39 UTC  CROP  P06 P06_c01.jpg scan_box=846,1478,1368,1657 size=700x240
2026-12-01 11:09:40 UTC  CROP  P07 P07_c01.jpg scan_box=160,1689,484,1888 size=700x430 on=page.jpg
2026-12-01 11:09:40 UTC  CROP  P08 P08_c01.jpg scan_box=0,2111,117,2156 size=700x269
2026-12-01 11:12:15 UTC  CROP  P06 P06_c02.jpg scan_box=1009,1559,1134,1625 size=700x370
2026-12-01 11:12:15 UTC  CROP  P01 P01_c07.jpg scan_box=703,160,838,243 size=700x430
2026-12-01 11:12:16 UTC  CROP  P01 P01_c08.jpg scan_box=1432,159,1563,238 size=700x422
2026-12-01 11:12:28 UTC  CROP  P06 P06_c03.jpg scan_box=1118,1559,1214,1625 size=700x481
2026-12-01 11:12:46 UTC  READINGS  places=8 letters=16 seen_sha256=53ce44e5934ffedb6c24f610d98aaebd0f670fb6ca2575468dd044b5e1c4eca1
2026-12-01 11:13:13 UTC  CROP  P01 P01_c09.jpg scan_box=1051,71,1233,133 size=700x238
2026-12-01 11:13:14 UTC  CROP  P01 P01_c10.jpg scan_box=1425,447,1628,535 size=700x303
2026-12-01 11:13:48 UTC  APPLY  places=8 changed=7 page_sha256=d4a19e8dfddba3180dc2788ebf31f1e74116d735a71dceb008b525790b243b16 answers_sha256=088f431128ad663aa934883623109cd8b4f4ba081b341cf5f153ff98f81b712a unknown_commands=0
2026-12-01 11:14:11 UTC  DONE  all conditions hold
2026-12-01 11:33:59 UTC  DONE  all conditions hold
```
