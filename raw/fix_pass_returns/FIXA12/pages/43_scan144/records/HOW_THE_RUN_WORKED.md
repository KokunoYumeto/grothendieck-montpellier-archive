# How the run worked: FIXA12_43_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA12_43_144

Page: cote 43, scan 144. Written by tools/done.py from out/progress.log, 2026-12-01 11:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:32:19 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=0
2026-12-01 10:34:10 UTC  CROP  P01 P01_c01.jpg scan_box=1284,111,1353,186 size=644x700
2026-12-01 10:34:10 UTC  CROP  P02 P02_c01.jpg scan_box=653,173,931,235 size=700x156
2026-12-01 10:34:11 UTC  CROP  P02 P02_c02.jpg scan_box=966,175,1234,236 size=700x159
2026-12-01 10:34:11 UTC  CROP  P03 P03_c01.jpg scan_box=1329,181,1578,242 size=700x171
2026-12-01 10:34:12 UTC  CROP  P04 P04_c01.jpg scan_box=619,227,815,286 size=700x211
2026-12-01 10:34:12 UTC  CROP  P05 P05_c01.jpg scan_box=891,233,1080,294 size=700x226
2026-12-01 10:34:12 UTC  CROP  P06 P06_c01.jpg scan_box=1355,238,1513,298 size=700x266
2026-12-01 10:34:13 UTC  CROP  P07 P07_c01.jpg scan_box=235,285,423,356 size=700x264
2026-12-01 10:34:14 UTC  CROP  P08 P08_c01.jpg scan_box=594,282,870,347 size=700x165
2026-12-01 10:34:25 UTC  CROP  P09 P09_c01.jpg scan_box=1329,420,1519,494 size=700x273
2026-12-01 10:34:26 UTC  CROP  P10 P10_c01.jpg scan_box=1349,557,1598,631 size=700x208
2026-12-01 10:34:26 UTC  CROP  P11 P11_c01.jpg scan_box=1412,655,1623,722 size=700x222 on=G04
2026-12-01 10:34:27 UTC  CROP  P11 P11_c02.jpg scan_box=1016,608,1274,680 size=700x195 on=G03
2026-12-01 10:34:27 UTC  CROP  P11 P11_c03.jpg scan_box=565,792,638,848 size=700x537
2026-12-01 10:34:28 UTC  CROP  P12 P12_c01.jpg scan_box=1038,786,1118,839 size=700x464
2026-12-01 10:34:28 UTC  CROP  P13 P13_c01.jpg scan_box=1481,773,1569,835 size=700x493
2026-12-01 10:34:41 UTC  CROP  P11 P11_c04.jpg scan_box=300,794,771,879 size=700x126
2026-12-01 10:34:41 UTC  CROP  P12 P12_c02.jpg scan_box=826,791,1228,866 size=700x131
2026-12-01 10:34:42 UTC  CROP  P13 P13_c02.jpg scan_box=1257,786,1664,864 size=700x134
2026-12-01 10:34:42 UTC  CROP  P14 P14_c01.jpg scan_box=299,897,881,1149 size=700x303 on=page.jpg
2026-12-01 10:34:43 UTC  CROP  P14 P14_c02.jpg scan_box=826,873,1286,1138 size=700x403 on=page.jpg
2026-12-01 10:34:43 UTC  CROP  P14 P14_c03.jpg scan_box=1274,858,1715,1134 size=700x438 on=page.jpg
2026-12-01 10:34:44 UTC  CROP  P15 P15_c01.jpg scan_box=1143,1102,1353,1189 size=700x290
2026-12-01 10:34:44 UTC  CROP  P16 P16_c01.jpg scan_box=1447,1098,1585,1184 size=700x436
2026-12-01 10:35:01 UTC  CROP  P11 P11_c05.jpg scan_box=1155,661,1305,721 size=700x280 on=G04
2026-12-01 10:35:01 UTC  CROP  P14 P14_c04.jpg scan_box=1255,1035,1526,1118 size=700x214 on=page.jpg
2026-12-01 10:35:02 UTC  CROP  P17 P17_c01.jpg scan_box=340,1714,672,1785 size=700x150
2026-12-01 10:35:02 UTC  CROP  P17 P17_c02.jpg scan_box=609,1700,927,1830 size=700x286
2026-12-01 10:35:03 UTC  CROP  P17 P17_c03.jpg scan_box=923,1679,1265,1793 size=700x233
2026-12-01 10:35:03 UTC  CROP  P17 P17_c04.jpg scan_box=1293,1695,1573,1816 size=700x302
2026-12-01 10:35:04 UTC  CROP  P17 P17_c05.jpg scan_box=1302,1783,1696,2039 size=700x455 on=page.jpg
2026-12-01 10:35:04 UTC  CROP  P17 P17_c06.jpg scan_box=236,1779,1318,1937 size=700x102 on=page.jpg
2026-12-01 10:35:31 UTC  CROP  P17 P17_c07.jpg scan_box=267,1810,791,1929 size=700x159 on=page.jpg
2026-12-01 10:35:31 UTC  CROP  P17 P17_c08.jpg scan_box=778,1806,1286,1941 size=700x186 on=page.jpg
2026-12-01 10:35:32 UTC  CROP  P17 P17_c09.jpg scan_box=304,1942,591,2041 size=700x241 on=G07
2026-12-01 10:35:32 UTC  CROP  P17 P17_c10.jpg scan_box=598,1958,904,2081 size=700x281 on=G07
2026-12-01 10:35:33 UTC  CROP  P17 P17_c11.jpg scan_box=917,1942,1196,2050 size=700x271 on=G07
2026-12-01 10:35:33 UTC  CROP  P17 P17_c12.jpg scan_box=1181,1942,1456,2044 size=700x260 on=G07
2026-12-01 10:35:34 UTC  CROP  P18 P18_c01.jpg scan_box=1187,2080,1288,2148 size=700x471
2026-12-01 10:35:35 UTC  CROP  P19 P19_c01.jpg scan_box=74,1767,244,1949 size=654x700 on=page.jpg
2026-12-01 10:35:48 UTC  CROP  P10 P10_c02.jpg scan_box=1357,560,1480,619 size=700x336
2026-12-01 10:35:48 UTC  CROP  P10 P10_c03.jpg scan_box=1476,557,1595,630 size=700x429
2026-12-01 10:35:49 UTC  CROP  P10 P10_c04.jpg scan_box=1159,661,1402,723 size=700x179 on=G04
2026-12-01 10:35:49 UTC  CROP  P14 P14_c05.jpg scan_box=664,956,826,1063 size=700x462 on=page.jpg
2026-12-01 10:35:50 UTC  CROP  P17 P17_c13.jpg scan_box=885,1830,1031,1913 size=700x398 on=page.jpg
2026-12-01 10:36:21 UTC  READINGS  places=19 letters=19 seen_sha256=60a2fe83455e2a20b2008ceadc2ea408729c0cbce36ce678d484bf5e03bf1736
2026-12-01 10:36:41 UTC  CROP  P11 P11_c06.jpg scan_box=478,791,537,865 size=558x700
2026-12-01 10:36:42 UTC  CROP  P11 P11_c07.jpg scan_box=631,786,699,861 size=635x700
2026-12-01 10:36:42 UTC  CROP  P12 P12_c03.jpg scan_box=990,792,1053,861 size=639x700
2026-12-01 10:36:43 UTC  CROP  P12 P12_c04.jpg scan_box=1104,784,1164,856 size=583x700
2026-12-01 10:36:43 UTC  CROP  P13 P13_c03.jpg scan_box=1434,786,1490,866 size=490x700
2026-12-01 10:36:44 UTC  CROP  P13 P13_c04.jpg scan_box=1548,774,1613,854 size=569x700
2026-12-01 10:36:44 UTC  CROP  P17 P17_c14.jpg scan_box=662,1702,842,1833 size=700x509
2026-12-01 10:36:45 UTC  CROP  P17 P17_c15.jpg scan_box=886,1834,1111,1913 size=700x246
2026-12-01 10:37:30 UTC  APPLY  places=19 changed=6 page_sha256=6b72ea1b88e520eb36a84dff2323d4f6bb829cf059dd5ed3caaa4dff54660ce0 answers_sha256=71627c7da1018f1d255aa420fb11a5fd111f22764d5ae48c57327039780aa2ff unknown_commands=0
2026-12-01 10:37:42 UTC  DONE  all conditions hold
2026-12-01 11:08:06 UTC  DONE  all conditions hold
```
