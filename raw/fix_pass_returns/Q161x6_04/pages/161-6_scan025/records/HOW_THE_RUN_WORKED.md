# How the run worked: Q161x6_04_161-6_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_04_161-6_025

Page: cote 161-6, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 09:06:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:48:23 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=31
2026-12-03 08:49:38 UTC  CROP  P02 P02_c01.jpg scan_box=822,163,909,244 size=700x652 on=G01
2026-12-03 08:49:39 UTC  CROP  P03 P03_c01.jpg scan_box=635,427,751,520 size=700x561 on=G02
2026-12-03 08:49:39 UTC  CROP  P04 P04_c01.jpg scan_box=1201,401,1490,499 size=700x237 on=G02
2026-12-03 08:49:39 UTC  CROP  P05 P05_c01.jpg scan_box=350,509,536,569 size=700x226 on=G02
2026-12-03 08:49:39 UTC  CROP  P06 P06_c01.jpg scan_box=797,488,1266,580 size=700x137 on=G02
2026-12-03 08:49:39 UTC  CROP  P07 P07_c01.jpg scan_box=341,579,571,642 size=700x192 on=G02
2026-12-03 08:49:40 UTC  CROP  P09 P09_c01.jpg scan_box=1034,709,1519,784 size=700x108 on=G03
2026-12-03 08:49:40 UTC  CROP  P10 P10_c01.jpg scan_box=1502,705,1609,791 size=700x563 on=G03
2026-12-03 08:49:40 UTC  CROP  P11 P11_c01.jpg scan_box=762,781,1092,845 size=700x136 on=G03
2026-12-03 08:49:40 UTC  CROP  P15 P15_c01.jpg scan_box=1168,1043,1555,1184 size=700x255 on=G04
2026-12-03 08:49:40 UTC  CROP  P16 P16_c01.jpg scan_box=623,1177,869,1280 size=700x293 on=G05
2026-12-03 08:49:40 UTC  CROP  P17 P17_c01.jpg scan_box=1281,1254,1540,1355 size=700x273 on=G05
2026-12-03 08:49:41 UTC  CROP  P18 P18_c01.jpg scan_box=332,1350,582,1438 size=700x246 on=G05
2026-12-03 08:49:41 UTC  CROP  P19 P19_c01.jpg scan_box=1342,1343,1629,1420 size=700x188 on=G05
2026-12-03 08:49:41 UTC  CROP  P20 P20_c01.jpg scan_box=972,1424,1144,1478 size=700x220 on=G06
2026-12-03 08:49:41 UTC  CROP  P21 P21_c01.jpg scan_box=463,1599,745,1657 size=700x144 on=G06
2026-12-03 08:49:41 UTC  CROP  P22 P22_c01.jpg scan_box=1251,1607,1490,1679 size=700x211 on=G06
2026-12-03 08:49:42 UTC  CROP  P23 P23_c01.jpg scan_box=811,1652,999,1736 size=700x313 on=G06
2026-12-03 08:49:42 UTC  CROP  P25 P25_c01.jpg scan_box=1157,1736,1631,1822 size=700x127 on=G06
2026-12-03 08:49:42 UTC  CROP  P26 P26_c01.jpg scan_box=1035,1819,1381,1885 size=700x134 on=G07
2026-12-03 08:49:42 UTC  CROP  P27 P27_c01.jpg scan_box=360,1885,597,1954 size=700x204 on=G07
2026-12-03 08:49:42 UTC  CROP  P28 P28_c01.jpg scan_box=1312,1860,1441,1927 size=700x364 on=G07
2026-12-03 08:49:43 UTC  CROP  P29 P29_c01.jpg scan_box=459,1947,608,2003 size=700x263 on=G07
2026-12-03 08:49:43 UTC  CROP  P30 P30_c01.jpg scan_box=966,1947,1071,1997 size=700x333 on=G07
2026-12-03 08:51:04 UTC  CROP  P26 P26_c02.jpg scan_box=1342,1831,1458,1893 size=700x374 on=G07
2026-12-03 08:51:04 UTC  CROP  P28 P28_c02.jpg scan_box=1307,1878,1434,1954 size=700x419 on=G07
2026-12-03 08:51:41 UTC  READINGS  places=24 letters=45 seen_sha256=3c7deedd0a040ddc25e8bf76634e72c8ea0ca4203221d21f2206c10637ba6ee1
2026-12-03 08:52:54 UTC  CROP  P28 P28_c03.jpg scan_box=1220,2002,1324,2086 size=700x565 on=G07
2026-12-03 08:54:21 UTC  APPLY  places=24 changed=8 page_sha256=415efa157a40a1c7b4db86fbbaa38b29a08333a4aa656ff8b6b878bcb8e46fcf answers_sha256=04d4aa3d7727b50f3508ddf6fd4c6e449e8b96749ca7b0d7f3087cc4aa5ee448 unknown_commands=0
2026-12-03 08:54:21 UTC  DONE  all conditions hold
2026-12-03 09:06:23 UTC  DONE  all conditions hold
```
