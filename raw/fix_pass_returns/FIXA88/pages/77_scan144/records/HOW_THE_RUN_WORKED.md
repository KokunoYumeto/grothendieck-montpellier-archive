# How the run worked: FIXA88_77_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA88_77_144

Page: cote 77, scan 144. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:41:25 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=0
2026-12-01 10:42:20 UTC  CROP  P01 P01_c01.jpg scan_box=1022,49,1188,129 size=700x337
2026-12-01 10:42:20 UTC  CROP  P02 P02_c01.jpg scan_box=1160,156,1350,230 size=700x273
2026-12-01 10:42:21 UTC  CROP  P03 P03_c01.jpg scan_box=1111,268,1295,345 size=700x293
2026-12-01 10:42:21 UTC  CROP  P04 P04_c01.jpg scan_box=1347,276,1524,343 size=700x265
2026-12-01 10:42:21 UTC  CROP  P05 P05_c01.jpg scan_box=818,399,954,471 size=700x371
2026-12-01 10:42:21 UTC  CROP  P06 P06_c01.jpg scan_box=562,485,686,585 size=700x565 on=G02
2026-12-01 10:42:21 UTC  CROP  P06 P06_c02.jpg scan_box=821,478,1115,583 size=700x250 on=G02
2026-12-01 10:42:21 UTC  CROP  P07 P07_c01.jpg scan_box=1258,578,1424,657 size=700x333
2026-12-01 10:42:21 UTC  CROP  P08 P08_c01.jpg scan_box=301,684,679,781 size=700x180
2026-12-01 10:42:21 UTC  CROP  P09 P09_c01.jpg scan_box=1257,681,1427,771 size=700x371
2026-12-01 10:42:21 UTC  CROP  P10 P10_c01.jpg scan_box=1438,616,1544,759 size=519x700
2026-12-01 10:42:21 UTC  CROP  P11 P11_c01.jpg scan_box=479,790,607,896 size=700x580
2026-12-01 10:42:22 UTC  CROP  P12 P12_c01.jpg scan_box=695,971,949,1078 size=700x295
2026-12-01 10:42:22 UTC  CROP  P12 P12_c02.jpg scan_box=1072,964,1282,1055 size=700x303
2026-12-01 10:42:41 UTC  CROP  P13 P13_c01.jpg scan_box=725,1164,1087,1271 size=700x207
2026-12-01 10:42:41 UTC  CROP  P13 P13_c02.jpg scan_box=1086,1170,1398,1240 size=700x157
2026-12-01 10:42:41 UTC  CROP  P14 P14_c01.jpg scan_box=681,1404,1068,1489 size=700x154 on=G04
2026-12-01 10:42:41 UTC  CROP  P14 P14_c02.jpg scan_box=1096,1399,1452,1489 size=700x177 on=G04
2026-12-01 10:42:41 UTC  CROP  P15 P15_c01.jpg scan_box=517,1533,660,1605 size=700x352
2026-12-01 10:42:41 UTC  CROP  P15 P15_c02.jpg scan_box=729,1530,846,1607 size=700x461
2026-12-01 10:42:41 UTC  CROP  P16 P16_c01.jpg scan_box=833,1519,969,1637 size=700x607
2026-12-01 10:42:41 UTC  CROP  P16 P16_c02.jpg scan_box=989,1525,1175,1621 size=700x361
2026-12-01 10:42:42 UTC  CROP  P16 P16_c03.jpg scan_box=1164,1523,1370,1615 size=700x313
2026-12-01 10:42:42 UTC  CROP  P17 P17_c01.jpg scan_box=1392,1552,1540,1613 size=700x289
2026-12-01 10:42:42 UTC  CROP  P18 P18_c01.jpg scan_box=337,1734,525,1820 size=700x320
2026-12-01 10:42:42 UTC  CROP  P18 P18_c02.jpg scan_box=519,1727,792,1823 size=700x246
2026-12-01 10:42:42 UTC  CROP  P19 P19_c01.jpg scan_box=975,1723,1245,1810 size=700x226
2026-12-01 10:42:42 UTC  CROP  P20 P20_c01.jpg scan_box=681,1916,827,2006 size=700x432
2026-12-01 10:42:42 UTC  CROP  P20 P20_c02.jpg scan_box=1008,1913,1156,2007 size=700x445
2026-12-01 10:42:42 UTC  CROP  P21 P21_c01.jpg scan_box=1166,2029,1340,2128 size=700x398
2026-12-01 10:42:42 UTC  CROP  P22 P22_c01.jpg scan_box=310,2114,813,2238 size=700x173 on=page.jpg
2026-12-01 10:42:42 UTC  CROP  P22 P22_c02.jpg scan_box=597,2181,1091,2337 size=700x221 on=page.jpg
2026-12-01 10:42:42 UTC  CROP  P22 P22_c03.jpg scan_box=1047,2177,1474,2329 size=700x249 on=page.jpg
2026-12-01 10:42:43 UTC  CROP  P22 P22_c04.jpg scan_box=1382,2181,1681,2349 size=700x393 on=page.jpg
2026-12-01 10:45:03 UTC  CROP  P22 P22_c05.jpg scan_box=820,2102,1115,2222 size=700x285 on=page.jpg
2026-12-01 10:46:08 UTC  READINGS  places=22 letters=40 seen_sha256=0fbf74200ec7e91989f39071804759d79e0908eac4b9a462407a982a9e430024
2026-12-01 10:47:01 UTC  APPLY  places=22 changed=6 page_sha256=f4b4b73b6c06362e5be7bd77e531dd144d26dd123d0d10ee35149491540df3c7 answers_sha256=039e9ccd2558c7f998d90476fbaa941d70cd8dfb0739e5febdc226a37ca39a4d unknown_commands=0
2026-12-01 10:47:12 UTC  DONE  all conditions hold
2026-12-01 11:20:37 UTC  DONE  all conditions hold
```
