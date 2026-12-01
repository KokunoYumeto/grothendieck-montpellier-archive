# How the run worked: FIXA88_77_146

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA88_77_146

Page: cote 77, scan 146. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:49:53 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=0
2026-12-01 10:50:10 UTC  CROP  P03 P03_c01.jpg scan_box=538,244,912,328 size=700x157
2026-12-01 10:50:10 UTC  CROP  P03 P03_c02.jpg scan_box=809,339,920,432 size=700x586
2026-12-01 10:50:10 UTC  CROP  P04 P04_c01.jpg scan_box=291,418,926,582 size=700x181 on=page.jpg
2026-12-01 10:50:11 UTC  CROP  P04 P04_c02.jpg scan_box=897,430,1544,562 size=700x143 on=page.jpg
2026-12-01 10:50:11 UTC  CROP  P04 P04_c03.jpg scan_box=175,538,818,774 size=700x257 on=page.jpg
2026-12-01 10:50:11 UTC  CROP  P04 P04_c04.jpg scan_box=830,542,1484,746 size=700x218 on=page.jpg
2026-12-01 10:50:21 UTC  CROP  P05 P05_c01.jpg scan_box=390,777,732,901 size=700x254
2026-12-01 10:50:21 UTC  CROP  P05 P05_c02.jpg scan_box=828,778,1226,932 size=700x271
2026-12-01 10:50:21 UTC  CROP  P06 P06_c01.jpg scan_box=339,921,934,1141 size=700x259 on=page.jpg
2026-12-01 10:50:21 UTC  CROP  P06 P06_c02.jpg scan_box=826,921,1480,1173 size=700x270 on=page.jpg
2026-12-01 10:50:21 UTC  CROP  P07 P07_c01.jpg scan_box=236,1264,684,1387 size=700x192
2026-12-01 10:50:22 UTC  CROP  P07 P07_c02.jpg scan_box=1013,1255,1602,1337 size=700x97
2026-12-01 10:50:33 UTC  CROP  P08 P08_c01.jpg scan_box=731,1307,1048,1396 size=700x197
2026-12-01 10:50:33 UTC  CROP  P08 P08_c02.jpg scan_box=1046,1307,1246,1413 size=700x371
2026-12-01 10:50:33 UTC  CROP  P08 P08_c03.jpg scan_box=1307,1321,1543,1406 size=700x252
2026-12-01 10:50:33 UTC  CROP  P09 P09_c01.jpg scan_box=424,1389,727,1499 size=700x254
2026-12-01 10:50:33 UTC  CROP  P10 P10_c01.jpg scan_box=846,1441,1483,1525 size=700x92
2026-12-01 10:50:33 UTC  CROP  P10 P10_c02.jpg scan_box=187,1591,838,1763 size=700x185 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P10 P10_c03.jpg scan_box=718,1595,1269,1775 size=700x229 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P10 P10_c04.jpg scan_box=1237,1603,1684,1783 size=700x282 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P11 P11_c01.jpg scan_box=710,1846,1169,2006 size=700x244 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P11 P11_c02.jpg scan_box=1129,1850,1652,2014 size=700x220 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P11 P11_c03.jpg scan_box=598,2037,1185,2213 size=700x210 on=page.jpg
2026-12-01 10:50:41 UTC  CROP  P11 P11_c04.jpg scan_box=1141,2025,1644,2205 size=700x250 on=page.jpg
2026-12-01 10:50:50 UTC  CROP  P11 P11_c05.jpg scan_box=311,2157,878,2293 size=700x168 on=page.jpg
2026-12-01 10:50:50 UTC  CROP  P11 P11_c06.jpg scan_box=842,2145,1401,2285 size=700x175 on=page.jpg
2026-12-01 10:50:50 UTC  CROP  P11 P11_c07.jpg scan_box=347,1962,1038,2106 size=700x146 on=page.jpg
2026-12-01 10:50:50 UTC  CROP  P11 P11_c08.jpg scan_box=1013,1974,1624,2102 size=700x147 on=page.jpg
2026-12-01 10:50:51 UTC  CROP  P09 P09_c02.jpg scan_box=335,1379,575,1551 size=700x502 on=page.jpg
2026-12-01 10:51:18 UTC  READINGS  places=11 letters=21 seen_sha256=658ff45e8161d237306e25f2e346ef21820759adbbbc49ef53f1fa16c28b3657
2026-12-01 10:51:31 UTC  CROP  P08 P08_c04.jpg scan_box=1291,1345,1531,1405 size=700x175
2026-12-01 10:51:31 UTC  CROP  P06 P06_c03.jpg scan_box=615,1189,735,1273 size=700x490 on=G03
2026-12-01 10:51:31 UTC  CROP  P11 P11_c09.jpg scan_box=351,2185,714,2285 size=700x193 on=page.jpg
2026-12-01 10:51:31 UTC  CROP  P11 P11_c10.jpg scan_box=331,1850,734,1970 size=700x208 on=page.jpg
2026-12-01 10:52:16 UTC  APPLY  places=11 changed=3 page_sha256=1b9c02d32c901ff08d9b4aef434d61c1b5a647baefc01f7cc8fff38ca2834179 answers_sha256=49b401f8d08560ae38c2ec9b3dde1e04560e0771587640dd59344f9d6f40911c unknown_commands=0
2026-12-01 10:52:17 UTC  DONE  all conditions hold
2026-12-01 11:20:38 UTC  DONE  all conditions hold
```
