# How the run worked: Q64_11_64_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_11_64_003

Page: cote 64, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:24:18 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=32
2026-12-03 12:26:05 UTC  CROP  P01 P01_c01.jpg scan_box=752,11,824,92 size=622x700 on=page.jpg
2026-12-03 12:26:05 UTC  CROP  P02 P02_c01.jpg scan_box=849,209,1497,306 size=700x105
2026-12-03 12:26:05 UTC  CROP  P04 P04_c01.jpg scan_box=288,390,429,467 size=700x382
2026-12-03 12:26:06 UTC  CROP  P06 P06_c01.jpg scan_box=472,480,552,563 size=675x700
2026-12-03 12:26:06 UTC  CROP  P07 P07_c01.jpg scan_box=688,539,800,626 size=700x544
2026-12-03 12:26:06 UTC  CROP  P08 P08_c01.jpg scan_box=863,609,1131,682 size=700x191
2026-12-03 12:26:06 UTC  CROP  P10 P10_c01.jpg scan_box=793,679,1028,766 size=700x259
2026-12-03 12:26:06 UTC  CROP  P11 P11_c01.jpg scan_box=534,832,1002,932 size=700x150
2026-12-03 12:26:06 UTC  CROP  P11 P11_c02.jpg scan_box=995,825,1491,929 size=700x147
2026-12-03 12:26:07 UTC  CROP  P12 P12_c01.jpg scan_box=229,955,307,1018 size=700x565
2026-12-03 12:26:07 UTC  CROP  P14 P14_c01.jpg scan_box=863,930,1025,1004 size=700x320
2026-12-03 12:26:07 UTC  CROP  P15 P15_c01.jpg scan_box=481,1017,870,1115 size=700x176
2026-12-03 12:26:07 UTC  CROP  P15 P15_c02.jpg scan_box=870,1014,1220,1111 size=700x194
2026-12-03 12:26:07 UTC  CROP  P16 P16_c01.jpg scan_box=372,1094,675,1177 size=700x192
2026-12-03 12:26:07 UTC  CROP  P17 P17_c01.jpg scan_box=451,1183,1018,1316 size=700x164
2026-12-03 12:26:08 UTC  CROP  P17 P17_c02.jpg scan_box=1015,1163,1403,1275 size=700x202
2026-12-03 12:26:08 UTC  CROP  P21 P21_c01.jpg scan_box=26,1387,395,1673 size=700x543
2026-12-03 12:26:08 UTC  CROP  P22 P22_c01.jpg scan_box=223,1504,711,1621 size=700x168
2026-12-03 12:26:08 UTC  CROP  P23 P23_c01.jpg scan_box=355,1585,701,1709 size=700x251
2026-12-03 12:26:08 UTC  CROP  P25 P25_c01.jpg scan_box=1162,1584,1259,1662 size=700x563
2026-12-03 12:26:08 UTC  CROP  P26 P26_c01.jpg scan_box=237,1749,297,1843 size=447x700
2026-12-03 12:26:08 UTC  CROP  P27 P27_c01.jpg scan_box=1125,1674,1334,1753 size=700x265
2026-12-03 12:26:09 UTC  CROP  P28 P28_c01.jpg scan_box=1360,1750,1563,1821 size=700x245
2026-12-03 12:26:09 UTC  CROP  P30 P30_c01.jpg scan_box=1270,1917,1592,2009 size=700x200
2026-12-03 12:26:09 UTC  CROP  P31 P31_c01.jpg scan_box=1345,2018,1522,2082 size=700x253
2026-12-03 12:26:09 UTC  CROP  P32 P32_c01.jpg scan_box=624,2202,906,2287 size=700x211
2026-12-03 12:26:09 UTC  CROP  P32 P32_c02.jpg scan_box=903,2190,1156,2284 size=700x260
2026-12-03 12:26:09 UTC  CROP  P33 P33_c01.jpg scan_box=4,1314,288,1670 size=558x700 on=page.jpg
2026-12-03 12:27:52 UTC  READINGS  places=25 letters=48 seen_sha256=fccb4cc5b76ca4529452b5fe0aaec3dac3bdf7c4fd9f246ec2d7f817cc1dd73f
2026-12-03 12:28:42 UTC  CROP  P01 P01_c02.jpg scan_box=287,2248,330,2304 size=538x700 on=G06
2026-12-03 12:28:43 UTC  CROP  P28 P28_c02.jpg scan_box=248,1868,769,1992 size=700x167
2026-12-03 12:30:57 UTC  CROP  X01 X01_c01.jpg scan_box=355,1609,508,1707 size=700x448 on=G04
2026-12-03 12:32:39 UTC  APPLY  places=25 changed=16 page_sha256=805c9117c826c21cc273f237eb8d679dac91485928436e069dd1a6aa5836b1f7 answers_sha256=2b8b4c0b0cb767a5a483731fd4dc618ef8e3969f60dcc1322f04c1cee6dc82b0 unknown_commands=0
2026-12-03 12:32:39 UTC  DONE  all conditions hold
```
