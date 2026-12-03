# How the run worked: Q29_27_29_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_27_29_181

Page: cote 29, scan 181. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 10 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 9 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:18:17 UTC  PLACES  places=22 pictures=4 his=10 placed_by_map=22
2026-12-03 14:19:41 UTC  CROP  P01 P01_c01.jpg scan_box=110,76,352,273 size=700x570
2026-12-03 14:19:41 UTC  CROP  P01 P01_c02.jpg scan_box=321,78,539,278 size=700x642
2026-12-03 14:19:41 UTC  CROP  P01 P01_c03.jpg scan_box=473,99,655,263 size=700x631
2026-12-03 14:19:41 UTC  CROP  P02 P02_c01.jpg scan_box=246,270,476,450 size=700x548
2026-12-03 14:19:41 UTC  CROP  P02 P02_c02.jpg scan_box=460,269,641,449 size=700x696
2026-12-03 14:19:41 UTC  CROP  P03 P03_c01.jpg scan_box=774,279,849,349 size=700x653
2026-12-03 14:19:42 UTC  CROP  P04 P04_c01.jpg scan_box=938,277,1044,354 size=700x508
2026-12-03 14:19:42 UTC  CROP  P05 P05_c01.jpg scan_box=186,515,790,605 size=700x104
2026-12-03 14:19:42 UTC  CROP  P05 P05_c02.jpg scan_box=941,603,1444,805 size=700x281
2026-12-03 14:19:42 UTC  CROP  P06 P06_c01.jpg scan_box=785,913,886,998 size=700x589
2026-12-03 14:19:42 UTC  CROP  P07 P07_c01.jpg scan_box=981,1000,1081,1072 size=700x504
2026-12-03 14:19:42 UTC  CROP  P08 P08_c01.jpg scan_box=1082,1006,1206,1064 size=700x327
2026-12-03 14:19:42 UTC  CROP  P09 P09_c01.jpg scan_box=1208,1000,1357,1077 size=700x362
2026-12-03 14:19:43 UTC  CROP  P10 P10_c01.jpg scan_box=1066,1105,1301,1202 size=700x289
2026-12-03 14:19:43 UTC  CROP  P11 P11_c01.jpg scan_box=616,1214,994,1297 size=700x154
2026-12-03 14:19:43 UTC  CROP  P11 P11_c02.jpg scan_box=996,1207,1577,1295 size=700x106
2026-12-03 14:19:43 UTC  CROP  P13 P13_c01.jpg scan_box=811,1285,1482,1375 size=700x94
2026-12-03 14:19:43 UTC  CROP  P14 P14_c01.jpg scan_box=762,1356,995,1426 size=700x210
2026-12-03 14:19:43 UTC  CROP  P15 P15_c01.jpg scan_box=1337,1359,1427,1421 size=700x482
2026-12-03 14:19:44 UTC  CROP  P16 P16_c01.jpg scan_box=1196,1404,1452,1478 size=700x202
2026-12-03 14:19:44 UTC  CROP  P17 P17_c01.jpg scan_box=1449,1431,1563,1507 size=700x467
2026-12-03 14:19:44 UTC  CROP  P18 P18_c01.jpg scan_box=909,1520,1189,1621 size=700x252
2026-12-03 14:19:44 UTC  CROP  P19 P19_c01.jpg scan_box=527,1615,944,1720 size=700x176
2026-12-03 14:19:44 UTC  CROP  P19 P19_c02.jpg scan_box=546,1731,821,1827 size=700x244
2026-12-03 14:19:44 UTC  CROP  P19 P19_c03.jpg scan_box=833,1724,1297,1826 size=700x154
2026-12-03 14:19:45 UTC  CROP  P20 P20_c01.jpg scan_box=950,1846,1045,1893 size=700x346
2026-12-03 14:19:45 UTC  CROP  P21 P21_c01.jpg scan_box=957,1885,1384,1982 size=700x159
2026-12-03 14:19:45 UTC  CROP  P22 P22_c01.jpg scan_box=802,1983,1255,2065 size=700x127
2026-12-03 14:19:45 UTC  CROP  P23 P23_c01.jpg scan_box=108,405,170,473 size=638x700 on=G01
2026-12-03 14:22:10 UTC  READINGS  places=22 letters=42 seen_sha256=3e76f246dc9b65d256809ebdff2c1985caaf122c115451ed9d1483b8c0543cb0
2026-12-03 14:25:18 UTC  CROP  X01 X01_c01.jpg scan_box=984,1353,1250,1425 size=700x189 on=G03
2026-12-03 14:28:11 UTC  APPLY  places=22 changed=18 page_sha256=bec173cbc93bd6bf59dbe8f750f133411312783e0a10523b11f3226655725aaf answers_sha256=f0fc52390707f96cf06b3fb6b885a91ad0d7e4a6f3111d60ed1598abf642bebc unknown_commands=0
2026-12-03 14:28:11 UTC  DONE-NOT-YET  1 missing
2026-12-03 14:29:20 UTC  CROP-REFUSED  P12 used=30 cap=29
2026-12-03 14:29:27 UTC  CROP  X02 X02_c01.jpg scan_box=199,1289,362,1367 size=700x335 on=G03
2026-12-03 14:29:53 UTC  APPLY  places=22 changed=18 page_sha256=bec173cbc93bd6bf59dbe8f750f133411312783e0a10523b11f3226655725aaf answers_sha256=f0fc52390707f96cf06b3fb6b885a91ad0d7e4a6f3111d60ed1598abf642bebc unknown_commands=0
2026-12-03 14:29:54 UTC  DONE  all conditions hold
2026-12-03 14:45:37 UTC  DONE  all conditions hold
```
