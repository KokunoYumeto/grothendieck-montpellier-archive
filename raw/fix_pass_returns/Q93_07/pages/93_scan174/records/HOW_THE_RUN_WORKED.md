# How the run worked: Q93_07_93_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_07_93_174

Page: cote 93, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 08:36:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:31:07 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=29
2026-12-03 08:32:09 UTC  CROP  P01 P01_c01.jpg scan_box=781,67,1025,143 size=700x218
2026-12-03 08:32:09 UTC  CROP  P02 P02_c01.jpg scan_box=1128,72,1288,142 size=700x306
2026-12-03 08:32:09 UTC  CROP  P03 P03_c01.jpg scan_box=764,345,842,541 size=279x700
2026-12-03 08:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=739,694,918,859 size=700x645 on=G03
2026-12-03 08:32:09 UTC  CROP  P05 P05_c01.jpg scan_box=368,1152,704,1241 size=700x185
2026-12-03 08:32:10 UTC  CROP  P07 P07_c01.jpg scan_box=1143,1172,1666,1275 size=700x138
2026-12-03 08:32:10 UTC  CROP  P07 P07_c02.jpg scan_box=1187,1279,1395,1339 size=700x202
2026-12-03 08:32:10 UTC  CROP  P08 P08_c01.jpg scan_box=557,1362,644,1434 size=700x579 on=G04
2026-12-03 08:32:10 UTC  CROP  P10 P10_c01.jpg scan_box=753,1376,906,1430 size=700x247 on=G04
2026-12-03 08:32:10 UTC  CROP  P11 P11_c01.jpg scan_box=1120,1323,1464,1406 size=700x169
2026-12-03 08:32:10 UTC  CROP  P14 P14_c01.jpg scan_box=1251,1491,1351,1554 size=700x441
2026-12-03 08:32:11 UTC  CROP  P17 P17_c01.jpg scan_box=498,1696,783,1783 size=700x214
2026-12-03 08:32:11 UTC  CROP  P18 P18_c01.jpg scan_box=804,1684,1055,1763 size=700x220
2026-12-03 08:32:11 UTC  CROP  P19 P19_c01.jpg scan_box=364,1811,786,1886 size=700x124
2026-12-03 08:32:11 UTC  CROP  P20 P20_c01.jpg scan_box=1192,1738,1392,1818 size=700x280
2026-12-03 08:32:11 UTC  CROP  P21 P21_c01.jpg scan_box=1422,1722,1652,1787 size=700x198
2026-12-03 08:32:11 UTC  CROP  P22 P22_c01.jpg scan_box=864,1813,1297,1898 size=700x137
2026-12-03 08:32:11 UTC  CROP  P22 P22_c02.jpg scan_box=1255,1771,1664,1852 size=700x139
2026-12-03 08:32:12 UTC  CROP  P23 P23_c01.jpg scan_box=1279,1895,1437,1969 size=700x328
2026-12-03 08:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=369,2038,481,2103 size=700x406
2026-12-03 08:32:12 UTC  CROP  P26 P26_c01.jpg scan_box=459,2072,752,2137 size=700x155
2026-12-03 08:32:12 UTC  CROP  P27 P27_c01.jpg scan_box=874,2046,1010,2111 size=700x335
2026-12-03 08:32:12 UTC  CROP  P28 P28_c01.jpg scan_box=1035,2044,1265,2111 size=700x204
2026-12-03 08:33:20 UTC  READINGS  places=21 letters=42 seen_sha256=eedb961f5c223bc559ae3201ea66452667d547bd45539b84e56f86e1fb010a46
2026-12-03 08:35:05 UTC  CROP  P12 P12_c01.jpg scan_box=941,1433,1042,1513 size=700x554 on=G04
2026-12-03 08:35:05 UTC  CROP  P25 P25_c01.jpg scan_box=557,2008,915,2093 size=700x166 on=G05
2026-12-03 08:35:05 UTC  CROP  P24 P24_c02.jpg scan_box=1333,2023,1571,2092 size=700x203
2026-12-03 08:36:43 UTC  APPLY  places=21 changed=6 page_sha256=3e62d11667144aa9df1c960259b052589a7e544540788b0a4cf738d7672c51ce answers_sha256=b3e8fc42a358461900bd53409d600c8ca80ab93b409880f42a96381385d3b19d unknown_commands=0
2026-12-03 08:36:43 UTC  DONE  all conditions hold
```
