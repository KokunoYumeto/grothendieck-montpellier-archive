# How the run worked: Q91_18_91_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_18_91_142

Page: cote 91, scan 142. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:55:45 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=14
2026-12-02 11:57:27 UTC  CROP  P02 P02_c01.jpg scan_box=928,150,1187,269 size=700x322
2026-12-02 11:57:28 UTC  CROP  P02 P02_c02.jpg scan_box=941,272,1248,371 size=700x226
2026-12-02 11:57:28 UTC  CROP  P02 P02_c03.jpg scan_box=1369,384,1520,514 size=700x603
2026-12-02 11:57:28 UTC  CROP  P04 P04_c01.jpg scan_box=955,688,1076,773 size=700x492
2026-12-02 11:57:28 UTC  CROP  P05 P05_c01.jpg scan_box=800,798,1249,928 size=700x203
2026-12-02 11:57:29 UTC  CROP  P05 P05_c02.jpg scan_box=844,908,1135,1003 size=700x229
2026-12-02 11:57:29 UTC  CROP  P07 P07_c01.jpg scan_box=1444,1128,1567,1201 size=700x415
2026-12-02 11:57:29 UTC  CROP  P08 P08_c01.jpg scan_box=809,1239,953,1331 size=700x447
2026-12-02 11:57:29 UTC  CROP  P08 P08_c02.jpg scan_box=1157,1231,1426,1338 size=700x278
2026-12-02 11:57:30 UTC  CROP  P09 P09_c01.jpg scan_box=556,1516,646,1602 size=700x669
2026-12-02 11:57:30 UTC  CROP  P10 P10_c01.jpg scan_box=1095,1514,1175,1595 size=691x700
2026-12-02 11:57:30 UTC  CROP  P11 P11_c01.jpg scan_box=524,1653,1046,1742 size=700x119
2026-12-02 11:57:30 UTC  CROP  P12 P12_c01.jpg scan_box=105,1739,772,1842 size=700x108
2026-12-02 11:57:30 UTC  CROP  P12 P12_c02.jpg scan_box=844,1737,1314,1833 size=700x143
2026-12-02 11:57:31 UTC  CROP  P13 P13_c01.jpg scan_box=1342,1735,1434,1822 size=700x662
2026-12-02 11:57:31 UTC  CROP  P14 P14_c01.jpg scan_box=1422,1734,1476,1813 size=478x700
2026-12-02 11:57:31 UTC  CROP  P15 P15_c01.jpg scan_box=1463,1737,1545,1813 size=700x649
2026-12-02 11:57:31 UTC  CROP  P16 P16_c01.jpg scan_box=1540,1736,1655,1832 size=700x584 on=G06
2026-12-02 11:57:32 UTC  CROP  P27 P27_c01.jpg scan_box=1427,1778,1604,1848 size=700x277 on=G06
2026-12-02 11:57:32 UTC  CROP  P28 P28_c01.jpg scan_box=763,1847,1190,1925 size=700x128
2026-12-02 11:57:32 UTC  CROP  P28 P28_c02.jpg scan_box=1006,1912,1255,1985 size=700x205
2026-12-02 11:57:32 UTC  CROP  P28 P28_c03.jpg scan_box=1142,1964,1513,2042 size=700x147
2026-12-02 11:59:54 UTC  CROP  P08 P08_c03.jpg scan_box=1227,1237,1301,1324 size=595x700
2026-12-02 11:59:54 UTC  CROP  P17 P17_c01.jpg scan_box=1420,1722,1639,1851 size=700x412 on=G06
2026-12-02 11:59:54 UTC  CROP  P28 P28_c04.jpg scan_box=1338,1974,1496,2034 size=700x266
2026-12-02 11:59:55 UTC  CROP  P28 P28_c05.jpg scan_box=1019,1912,1100,1986 size=700x640
2026-12-02 12:01:28 UTC  READINGS  places=25 letters=47 seen_sha256=0a4c0ec13f0fea36ef4b5fcef818c6b2cae50d8079dadd31695b97959915f050
2026-12-02 12:06:02 UTC  CROP  P08 P08_c04.jpg scan_box=964,1303,1166,1371 size=700x236
2026-12-02 12:06:02 UTC  CROP  P08 P08_c05.jpg scan_box=647,1385,977,1482 size=700x206 on=G05
2026-12-02 12:06:03 UTC  CROP  X01 X01_c01.jpg scan_box=428,390,1257,508 size=700x100 on=G02
2026-12-02 12:06:03 UTC  CROP  X02 X02_c01.jpg scan_box=1423,1713,1620,1796 size=700x295 on=G06
2026-12-02 12:06:03 UTC  CROP  X03 X03_c01.jpg scan_box=1435,1764,1534,1833 size=700x488 on=G06
2026-12-02 12:06:03 UTC  CROP  X04 X04_c01.jpg scan_box=1487,1762,1615,1845 size=700x454 on=G06
2026-12-02 12:10:01 UTC  APPLY  places=25 changed=12 page_sha256=c2805e4b1c25fd2b1664f1cd4147727fc338e9914fb44236729b04aba82b6fa2 answers_sha256=cb831f1cad8d8420f16ce3d3792252ca42f7a3186116061cf7fec0640ceaade0 unknown_commands=1
2026-12-02 12:10:01 UTC  DONE  all conditions hold
2026-12-02 12:10:24 UTC  APPLY  places=25 changed=12 page_sha256=e51da481bec82f8db0ec119a1e89276035d36702934dbdfa17b840a7d1c23554 answers_sha256=b42539c341dfc693a957da53b62de78cfbf30d489dd11deaf5259bdb4469702a unknown_commands=0
2026-12-02 12:10:24 UTC  DONE  all conditions hold
2026-12-02 12:13:39 UTC  DONE  all conditions hold
```
