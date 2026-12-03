# How the run worked: Q137_03_137_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_03_137_008

Page: cote 137, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 11:58:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:52:59 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=35
2026-12-03 11:54:03 UTC  CROP  P02 P02_c01.jpg scan_box=406,115,487,171 size=700x484
2026-12-03 11:54:03 UTC  CROP  P03 P03_c01.jpg scan_box=928,114,997,183 size=700x700
2026-12-03 11:54:03 UTC  CROP  P05 P05_c01.jpg scan_box=658,252,858,323 size=700x248
2026-12-03 11:54:04 UTC  CROP  P06 P06_c01.jpg scan_box=789,395,863,451 size=700x530
2026-12-03 11:54:04 UTC  CROP  P07 P07_c01.jpg scan_box=868,365,1040,450 size=700x346
2026-12-03 11:54:04 UTC  CROP  P08 P08_c01.jpg scan_box=1149,380,1217,450 size=680x700
2026-12-03 11:54:04 UTC  CROP  P09 P09_c01.jpg scan_box=210,527,307,601 size=700x534
2026-12-03 11:54:04 UTC  CROP  P10 P10_c01.jpg scan_box=588,526,809,594 size=700x215
2026-12-03 11:54:04 UTC  CROP  P11 P11_c01.jpg scan_box=334,671,438,757 size=700x579
2026-12-03 11:54:05 UTC  CROP  P12 P12_c01.jpg scan_box=1082,633,1342,721 size=700x237
2026-12-03 11:54:05 UTC  CROP  P14 P14_c01.jpg scan_box=216,937,359,1023 size=700x421
2026-12-03 11:54:05 UTC  CROP  P15 P15_c01.jpg scan_box=369,939,478,1031 size=700x591
2026-12-03 11:54:05 UTC  CROP  P17 P17_c01.jpg scan_box=381,1168,488,1293 size=599x700
2026-12-03 11:54:05 UTC  CROP  P18 P18_c01.jpg scan_box=475,1148,827,1342 size=700x386
2026-12-03 11:54:05 UTC  CROP  P18 P18_c02.jpg scan_box=813,1154,1085,1250 size=700x247
2026-12-03 11:54:05 UTC  CROP  P19 P19_c01.jpg scan_box=1116,1135,1223,1276 size=531x700
2026-12-03 11:54:06 UTC  CROP  P20 P20_c01.jpg scan_box=1222,1142,1487,1281 size=700x367
2026-12-03 11:54:06 UTC  CROP  P23 P23_c01.jpg scan_box=1295,1370,1380,1440 size=700x576
2026-12-03 11:54:06 UTC  CROP  P24 P24_c01.jpg scan_box=1359,1369,1461,1443 size=700x508
2026-12-03 11:54:06 UTC  CROP  P25 P25_c01.jpg scan_box=507,1654,761,1726 size=700x198
2026-12-03 11:54:06 UTC  CROP  P30 P30_c01.jpg scan_box=1145,1806,1441,1894 size=700x208
2026-12-03 11:54:06 UTC  CROP  P31 P31_c01.jpg scan_box=374,1887,754,1998 size=700x204
2026-12-03 11:54:07 UTC  CROP  P31 P31_c02.jpg scan_box=719,1895,970,2003 size=700x301
2026-12-03 11:54:07 UTC  CROP  P32 P32_c01.jpg scan_box=1062,1904,1197,1971 size=700x347
2026-12-03 11:54:07 UTC  CROP  P34 P34_c01.jpg scan_box=196,1991,717,2096 size=700x141
2026-12-03 11:54:07 UTC  CROP  P35 P35_c01.jpg scan_box=644,2134,1033,2204 size=700x126
2026-12-03 11:55:21 UTC  READINGS  places=25 letters=49 seen_sha256=f615e8ca6387f2e6ab2cb82e7f46a3d6dda075234e16cd5f0824e7ec16d74bea
2026-12-03 11:56:30 UTC  CROP  P18 P18_c03.jpg scan_box=556,1150,645,1243 size=670x700
2026-12-03 11:56:30 UTC  CROP  P31 P31_c03.jpg scan_box=888,1894,975,1988 size=648x700
2026-12-03 11:56:30 UTC  CROP  P34 P34_c02.jpg scan_box=392,2004,725,2075 size=700x149
2026-12-03 11:56:30 UTC  CROP  X01 X01_c01.jpg scan_box=984,995,1314,1069 size=700x157 on=G03
2026-12-03 11:58:44 UTC  APPLY  places=25 changed=16 page_sha256=497cfa71d208def861166a99addf0514d404911fd799ec1f4ec12adbae73f490 answers_sha256=c88a7aa8679365b39c65b0f364453ef0f60fd53e5b8610d78a58b72820278198 unknown_commands=0
2026-12-03 11:58:44 UTC  DONE  all conditions hold
```
