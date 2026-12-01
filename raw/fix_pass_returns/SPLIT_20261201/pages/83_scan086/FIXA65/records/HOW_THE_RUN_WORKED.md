# How the run worked: FIXA65_83_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_086

Page: cote 83, scan 86. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:28:54 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=16
2026-12-01 15:29:19 UTC  CROP  P02 P02_c01.jpg scan_box=744,69,1144,165 size=700x168 on=G01
2026-12-01 15:29:19 UTC  CROP  P04 P04_c01.jpg scan_box=565,138,1134,280 size=700x175 on=G01
2026-12-01 15:29:19 UTC  CROP  P04 P04_c02.jpg scan_box=1360,162,1535,276 size=700x456 on=G01
2026-12-01 15:29:19 UTC  CROP  P05 P05_c01.jpg scan_box=634,249,862,329 size=700x246 on=G01
2026-12-01 15:29:19 UTC  CROP  P06 P06_c01.jpg scan_box=1224,309,1496,417 size=700x278 on=G01
2026-12-01 15:29:19 UTC  CROP  P06 P06_c02.jpg scan_box=239,392,581,516 size=700x254 on=G01
2026-12-01 15:29:19 UTC  CROP  P07 P07_c01.jpg scan_box=239,513,499,610 size=700x261 on=G01
2026-12-01 15:29:19 UTC  CROP  P08 P08_c01.jpg scan_box=787,508,1107,591 size=700x182 on=G01
2026-12-01 15:29:19 UTC  CROP  P10 P10_c01.jpg scan_box=976,868,1365,970 size=700x184 on=G02
2026-12-01 15:29:20 UTC  CROP  P12 P12_c01.jpg scan_box=876,1162,1492,1265 size=700x117 on=G02
2026-12-01 15:29:20 UTC  CROP  P16 P16_c01.jpg scan_box=511,1452,591,1534 size=683x700 on=G03
2026-12-01 15:29:20 UTC  CROP  P17 P17_c01.jpg scan_box=1034,1421,1143,1504 size=700x533 on=G03
2026-12-01 15:29:20 UTC  CROP  P18 P18_c01.jpg scan_box=1067,1504,1318,1615 size=700x310 on=G03
2026-12-01 15:29:20 UTC  CROP  P18 P18_c02.jpg scan_box=1331,1504,1539,1617 size=700x380 on=G03
2026-12-01 15:29:20 UTC  CROP  P18 P18_c03.jpg scan_box=718,1549,768,1615 size=530x700 on=G03
2026-12-01 15:29:20 UTC  CROP  P19 P19_c01.jpg scan_box=256,1639,462,1717 size=700x265 on=G03
2026-12-01 15:29:20 UTC  CROP  P21 P21_c01.jpg scan_box=624,1698,853,1824 size=700x385 on=G03
2026-12-01 15:29:20 UTC  CROP  P21 P21_c02.jpg scan_box=924,1707,1212,1817 size=700x267 on=G03
2026-12-01 15:29:20 UTC  CROP  P21 P21_c03.jpg scan_box=1073,1808,1608,1917 size=700x143 on=G03
2026-12-01 15:29:37 UTC  CROP  P22 P22_c01.jpg scan_box=954,2080,1325,2167 size=700x164 on=G04
2026-12-01 15:29:37 UTC  CROP  P23 P23_c01.jpg scan_box=1356,2127,1599,2214 size=700x251 on=G04
2026-12-01 15:29:37 UTC  CROP  P24 P24_c01.jpg scan_box=269,2222,675,2313 size=700x157 on=G04
2026-12-01 15:29:37 UTC  CROP  P24 P24_c02.jpg scan_box=611,2222,966,2308 size=700x170 on=G04
2026-12-01 15:29:37 UTC  CROP  P24 P24_c03.jpg scan_box=969,2222,1540,2326 size=700x127 on=G04
2026-12-01 15:29:37 UTC  CROP  P25 P25_c01.jpg scan_box=167,1749,406,1866 size=700x343 on=M01
2026-12-01 15:29:37 UTC  CROP  P25 P25_c02.jpg scan_box=15,1857,412,2069 size=700x374 on=M01
2026-12-01 15:29:37 UTC  CROP  P25 P25_c03.jpg scan_box=15,1935,243,2091 size=700x479 on=M01
2026-12-01 15:29:37 UTC  CROP  P10 P10_c02.jpg scan_box=984,882,1336,945 size=700x125 on=G02
2026-12-01 15:29:37 UTC  CROP  P08 P08_c02.jpg scan_box=1171,500,1301,598 size=700x528 on=G01
2026-12-01 15:29:37 UTC  CROP  P04 P04_c03.jpg scan_box=569,159,701,242 size=700x440 on=G01
2026-12-01 15:30:01 UTC  READINGS  places=17 letters=29 seen_sha256=8fb6521e037081ad5c6afb17063bdbee59b486b7e480b9d5534e6a089b9d5c27
2026-12-01 15:30:54 UTC  CROP  P04 P04_c04.jpg scan_box=772,132,1132,258 size=700x245 on=G01
2026-12-01 15:30:54 UTC  CROP  P04 P04_c05.jpg scan_box=1392,207,1667,281 size=700x188 on=G01
2026-12-01 15:30:54 UTC  CROP  P08 P08_c03.jpg scan_box=287,1378,535,1446 size=700x192 on=G03
2026-12-01 15:30:54 UTC  CROP  P18 P18_c04.jpg scan_box=1431,1474,1504,1559 size=601x700 on=G03
2026-12-01 15:30:54 UTC  CROP  P21 P21_c04.jpg scan_box=1037,1761,1294,1873 size=700x305 on=G03
2026-12-01 15:30:54 UTC  CROP  P24 P24_c04.jpg scan_box=377,2226,496,2305 size=700x465 on=G04
2026-12-01 15:30:55 UTC  CROP  P23 P23_c02.jpg scan_box=1311,2149,1445,2220 size=700x371 on=G04
2026-12-01 15:32:37 UTC  APPLY  places=17 changed=8 page_sha256=c333ece0813b07a86c913a471605e47035280906ac7f685a94733197ac8ae0cf answers_sha256=7118d26bef49766d685a432d95d53cdb09c646c0969a2cc6a081bbdc48a2ff7c unknown_commands=0
2026-12-01 15:32:39 UTC  DONE  all conditions hold
2026-12-01 15:38:53 UTC  DONE  all conditions hold
```
