# How the run worked: Q57_19_57_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_19_57_091

Page: cote 57, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 11:49:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:43:41 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=19
2026-12-03 11:44:48 UTC  CROP  P03 P03_c01.jpg scan_box=1419,318,1511,372 size=700x411
2026-12-03 11:44:49 UTC  CROP  P04 P04_c01.jpg scan_box=895,422,964,488 size=700x670
2026-12-03 11:44:49 UTC  CROP  P05 P05_c01.jpg scan_box=413,512,579,618 size=700x447
2026-12-03 11:44:49 UTC  CROP  P07 P07_c01.jpg scan_box=633,721,786,813 size=700x421
2026-12-03 11:44:49 UTC  CROP  P07 P07_c02.jpg scan_box=893,696,1067,807 size=700x447
2026-12-03 11:44:49 UTC  CROP  P08 P08_c01.jpg scan_box=259,945,330,1007 size=700x611
2026-12-03 11:44:49 UTC  CROP  P09 P09_c01.jpg scan_box=1456,911,1540,980 size=700x575
2026-12-03 11:44:50 UTC  CROP  P12 P12_c01.jpg scan_box=272,1405,738,1489 size=700x126 on=G04
2026-12-03 11:44:50 UTC  CROP  P13 P13_c01.jpg scan_box=587,1507,689,1606 size=700x679
2026-12-03 11:44:50 UTC  CROP  P13 P13_c02.jpg scan_box=758,1761,928,1858 size=700x399
2026-12-03 11:44:50 UTC  CROP  P13 P13_c03.jpg scan_box=564,1879,817,1992 size=700x313
2026-12-03 11:44:50 UTC  CROP  P14 P14_c01.jpg scan_box=520,1979,657,2051 size=700x368 on=G05
2026-12-03 11:44:50 UTC  CROP  P15 P15_c01.jpg scan_box=1516,1955,1643,2041 size=700x474 on=G05
2026-12-03 11:44:50 UTC  CROP  P16 P16_c01.jpg scan_box=1409,1874,1656,1971 size=700x275 on=G05
2026-12-03 11:44:51 UTC  CROP  P17 P17_c01.jpg scan_box=775,2056,904,2121 size=700x353 on=G05
2026-12-03 11:44:51 UTC  CROP  P18 P18_c01.jpg scan_box=1048,2031,1326,2114 size=700x209
2026-12-03 11:44:51 UTC  CROP  P19 P19_c01.jpg scan_box=1314,1992,1556,2053 size=700x176
2026-12-03 11:44:51 UTC  CROP  P20 P20_c01.jpg scan_box=19,914,239,1162 size=621x700 on=G03
2026-12-03 11:46:13 UTC  READINGS  places=15 letters=28 seen_sha256=dda92724aa788a70108a8f815395d424d960c21776674bfbd21298c25a3712ce
2026-12-03 11:47:22 UTC  CROP  P20 P20_c02.jpg scan_box=23,1007,235,1079 size=700x238 on=G03
2026-12-03 11:47:22 UTC  CROP  P08 P08_c02.jpg scan_box=1305,801,1659,958 size=700x310 on=page.jpg
2026-12-03 11:49:31 UTC  APPLY  places=15 changed=6 page_sha256=98fd70ab5da17f462708d33f20ef890669e7b539335a864691fcdca88c07c758 answers_sha256=f726157da1cb2aef851ec2223ba9bc324d97c692ab84fe744881d15d9e058bd0 unknown_commands=0
2026-12-03 11:49:31 UTC  DONE  all conditions hold
```
