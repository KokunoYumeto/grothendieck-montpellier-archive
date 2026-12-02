# How the run worked: Q84_11_84_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_11_84_190

Page: cote 84, scan 190. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:59 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-02 11:46:04 UTC  CROP  P01 P01_c01.jpg scan_box=206,52,282,141 size=598x700
2026-12-02 11:46:04 UTC  CROP  P02 P02_c01.jpg scan_box=413,48,615,119 size=700x246
2026-12-02 11:46:04 UTC  CROP  P04 P04_c01.jpg scan_box=211,155,632,249 size=700x156
2026-12-02 11:46:04 UTC  CROP  P04 P04_c02.jpg scan_box=165,257,708,328 size=700x92
2026-12-02 11:46:05 UTC  CROP  P05 P05_c01.jpg scan_box=339,327,763,444 size=700x193
2026-12-02 11:46:05 UTC  CROP  P06 P06_c01.jpg scan_box=339,463,482,569 size=700x519
2026-12-02 11:46:06 UTC  CROP  P06 P06_c02.jpg scan_box=661,448,934,563 size=700x295
2026-12-02 11:46:06 UTC  CROP  P07 P07_c01.jpg scan_box=608,566,1055,695 size=700x202
2026-12-02 11:46:06 UTC  CROP  P08 P08_c01.jpg scan_box=328,825,575,959 size=700x380 on=G03
2026-12-02 11:46:06 UTC  CROP  P09 P09_c01.jpg scan_box=617,858,824,1000 size=700x480
2026-12-02 11:46:07 UTC  CROP  P10 P10_c01.jpg scan_box=1067,794,1462,943 size=700x264
2026-12-02 11:46:07 UTC  CROP  P13 P13_c01.jpg scan_box=962,973,1229,1127 size=700x404
2026-12-02 11:46:07 UTC  CROP  P13 P13_c02.jpg scan_box=1265,947,1522,1098 size=700x411
2026-12-02 11:46:07 UTC  CROP  P15 P15_c01.jpg scan_box=536,1223,997,1354 size=700x199
2026-12-02 11:46:07 UTC  CROP  P17 P17_c01.jpg scan_box=1170,1199,1465,1290 size=700x216
2026-12-02 11:46:08 UTC  CROP  P18 P18_c01.jpg scan_box=880,1321,1233,1702 size=649x700
2026-12-02 11:46:08 UTC  CROP  P18 P18_c02.jpg scan_box=1223,1281,1597,1680 size=656x700
2026-12-02 11:46:08 UTC  CROP  P18 P18_c03.jpg scan_box=1109,1271,1257,1327 size=700x265
2026-12-02 11:46:08 UTC  CROP  P19 P19_c01.jpg scan_box=443,1761,1005,1856 size=700x118
2026-12-02 11:46:08 UTC  CROP  P20 P20_c01.jpg scan_box=807,1787,1280,1919 size=700x195
2026-12-02 11:46:09 UTC  CROP  P20 P20_c02.jpg scan_box=1278,1755,1654,1924 size=700x315
2026-12-02 11:46:09 UTC  CROP  P21 P21_c01.jpg scan_box=281,1956,354,2028 size=700x690
2026-12-02 11:46:09 UTC  CROP  P22 P22_c01.jpg scan_box=534,2016,686,2086 size=700x322
2026-12-02 11:46:09 UTC  CROP  P23 P23_c01.jpg scan_box=715,1937,1236,2043 size=700x142
2026-12-02 11:46:09 UTC  CROP  P23 P23_c02.jpg scan_box=860,2037,1237,2184 size=700x273
2026-12-02 11:48:32 UTC  READINGS  places=20 letters=38 seen_sha256=36b9c1a381cf9365c01006ea5cb81b1bc6ab82fe344585d4be5bac751f120e16
2026-12-02 11:50:32 UTC  CROP  P05 P05_c02.jpg scan_box=395,329,461,406 size=600x700
2026-12-02 11:50:32 UTC  CROP  P05 P05_c03.jpg scan_box=922,329,1092,402 size=700x301
2026-12-02 11:50:32 UTC  CROP  P18 P18_c04.jpg scan_box=1322,1305,1428,1395 size=700x594
2026-12-02 11:50:32 UTC  CROP  P13 P13_c03.jpg scan_box=1297,956,1410,1013 size=700x353
2026-12-02 11:53:46 UTC  APPLY  places=20 changed=13 page_sha256=1c346120259b5d915ea7380ae3a0390b0074654963e1894f62835da1c99c7e8a answers_sha256=2c808674df3843a74f6198027e981099168c6e34d9b530ee4c6823037eaf6ef8 unknown_commands=0
2026-12-02 11:53:46 UTC  DONE  all conditions hold
2026-12-02 12:10:44 UTC  DONE  all conditions hold
```
