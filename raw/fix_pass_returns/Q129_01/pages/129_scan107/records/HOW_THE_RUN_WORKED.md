# How the run worked: Q129_01_129_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q129_01_129_107

Page: cote 129, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 8 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:17 UTC  PLACES  places=23 pictures=5 his=4 placed_by_map=11
2026-12-02 08:34:11 UTC  CROP  P06 P06_c01.jpg scan_box=377,579,633,680 size=700x276
2026-12-02 08:34:11 UTC  CROP  P07 P07_c01.jpg scan_box=708,606,848,688 size=700x410
2026-12-02 08:34:11 UTC  CROP  P07 P07_c02.jpg scan_box=1078,600,1301,690 size=700x283
2026-12-02 08:34:11 UTC  CROP  P09 P09_c01.jpg scan_box=1018,911,1261,1104 size=700x556 on=G03
2026-12-02 08:34:12 UTC  CROP  P09 P09_c02.jpg scan_box=902,1116,1354,1267 size=700x234
2026-12-02 08:34:12 UTC  CROP  P10 P10_c01.jpg scan_box=864,1307,1395,1461 size=700x203
2026-12-02 08:34:12 UTC  CROP  P11 P11_c01.jpg scan_box=1131,1448,1571,1567 size=700x189
2026-12-02 08:34:12 UTC  CROP  P12 P12_c01.jpg scan_box=313,1754,406,1840 size=700x647 on=G05
2026-12-02 08:34:12 UTC  CROP  P13 P13_c01.jpg scan_box=405,1730,450,1828 size=321x700 on=G05
2026-12-02 08:34:12 UTC  CROP  P15 P15_c01.jpg scan_box=450,1669,518,1825 size=305x700 on=G05
2026-12-02 08:34:12 UTC  CROP  P16 P16_c01.jpg scan_box=654,1825,713,1933 size=382x700
2026-12-02 08:34:13 UTC  CROP  P17 P17_c01.jpg scan_box=742,1817,797,1933 size=332x700
2026-12-02 08:34:13 UTC  CROP  P18 P18_c01.jpg scan_box=879,1769,959,1911 size=394x700
2026-12-02 08:34:13 UTC  CROP  P19 P19_c01.jpg scan_box=1123,1730,1182,1885 size=266x700
2026-12-02 08:34:13 UTC  CROP  P20 P20_c01.jpg scan_box=1196,1694,1262,1886 size=241x700
2026-12-02 08:34:13 UTC  CROP  P21 P21_c01.jpg scan_box=743,1521,807,1620 size=453x700
2026-12-02 08:34:13 UTC  CROP  P22 P22_c01.jpg scan_box=822,1484,886,1617 size=337x700
2026-12-02 08:34:14 UTC  CROP  P23 P23_c01.jpg scan_box=1150,1484,1206,1619 size=290x700
2026-12-02 08:34:14 UTC  CROP  P24 P24_c01.jpg scan_box=1160,1448,1263,1620 size=419x700
2026-12-02 08:34:14 UTC  CROP  P25 P25_c01.jpg scan_box=1202,1452,1264,1619 size=260x700
2026-12-02 08:34:14 UTC  CROP  P26 P26_c01.jpg scan_box=756,1592,1252,1686 size=700x133
2026-12-02 08:34:14 UTC  CROP  P27 P27_c01.jpg scan_box=514,940,846,1512 size=406x700 on=page.jpg
2026-12-02 08:34:14 UTC  CROP  P28 P28_c01.jpg scan_box=1315,22,1654,667 size=368x700 on=page.jpg
2026-12-02 08:34:15 UTC  CROP  P29 P29_c01.jpg scan_box=1235,601,1658,1257 size=451x700 on=page.jpg
2026-12-02 08:34:15 UTC  CROP  X01 X01_c01.jpg scan_box=644,450,1123,583 size=700x194 on=G01
2026-12-02 08:36:03 UTC  READINGS  places=23 letters=43 seen_sha256=472ae6b0f32adf90e8b6ab57fba6c4b0087a41ec4da0b222f1a3da057b63d48f
2026-12-02 08:37:19 UTC  CROP  P27 P27_c02.jpg scan_box=1046,913,1228,1023 size=700x423 on=G03
2026-12-02 08:37:19 UTC  CROP  P29 P29_c02.jpg scan_box=567,1135,690,1348 size=404x700 on=page.jpg
2026-12-02 08:37:19 UTC  CROP  P18 P18_c02.jpg scan_box=969,1730,1048,1902 size=322x700
2026-12-02 08:38:47 UTC  CROP  P08 P08_c01.jpg scan_box=305,861,615,941 size=700x181
2026-12-02 08:38:47 UTC  CROP  X02 X02_c01.jpg scan_box=809,1840,1123,1948 size=700x241 on=G05
2026-12-02 08:41:12 UTC  APPLY  places=23 changed=9 page_sha256=35d2afdc74da0ee780a2ba592fce92e1414d050a1eea3c6831ebd519756323f6 answers_sha256=addadaa74d34db41c9ca75b739acbab442f99bb3247ad1bbedb3de63cd20d64b unknown_commands=1
2026-12-02 08:41:12 UTC  DONE  all conditions hold
2026-12-02 08:42:35 UTC  DONE  all conditions hold
2026-12-02 09:12:01 UTC  DONE  all conditions hold
```
