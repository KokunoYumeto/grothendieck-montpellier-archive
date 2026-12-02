# How the run worked: Q161x6_05_161-6_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_05_161-6_029

Page: cote 161-6, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 24 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:23:07 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=48
2026-12-02 09:24:38 UTC  CROP  P01 P01_c01.jpg scan_box=1023,298,1128,373 size=700x500
2026-12-02 09:24:39 UTC  CROP  P02 P02_c01.jpg scan_box=471,458,628,514 size=700x250
2026-12-02 09:24:39 UTC  CROP  P06 P06_c01.jpg scan_box=252,528,359,578 size=700x327
2026-12-02 09:24:39 UTC  CROP  P08 P08_c01.jpg scan_box=703,578,1009,675 size=700x222
2026-12-02 09:24:39 UTC  CROP  P09 P09_c01.jpg scan_box=1097,569,1178,681 size=506x700
2026-12-02 09:24:40 UTC  CROP  P09 P09_c02.jpg scan_box=1268,569,1677,709 size=700x240
2026-12-02 09:24:40 UTC  CROP  P10 P10_c01.jpg scan_box=914,665,1088,756 size=700x366
2026-12-02 09:24:40 UTC  CROP  P13 P13_c01.jpg scan_box=781,815,957,889 size=700x294
2026-12-02 09:24:41 UTC  CROP  P14 P14_c01.jpg scan_box=945,822,1002,876 size=700x663
2026-12-02 09:24:41 UTC  CROP  P15 P15_c01.jpg scan_box=1347,810,1417,868 size=700x580
2026-12-02 09:24:41 UTC  CROP  P16 P16_c01.jpg scan_box=1434,767,1702,914 size=700x384
2026-12-02 09:24:41 UTC  CROP  P17 P17_c01.jpg scan_box=413,821,546,875 size=700x284
2026-12-02 09:24:41 UTC  CROP  P19 P19_c01.jpg scan_box=1426,856,1696,942 size=700x223
2026-12-02 09:24:42 UTC  CROP  P20 P20_c01.jpg scan_box=245,930,406,989 size=700x257
2026-12-02 09:24:42 UTC  CROP  P22 P22_c01.jpg scan_box=1130,1068,1689,1142 size=700x93
2026-12-02 09:24:42 UTC  CROP  P23 P23_c01.jpg scan_box=369,1125,512,1187 size=700x303
2026-12-02 09:24:42 UTC  CROP  P24 P24_c01.jpg scan_box=1216,1202,1318,1288 size=700x590
2026-12-02 09:24:42 UTC  CROP  P25 P25_c01.jpg scan_box=581,1231,845,1340 size=700x289
2026-12-02 09:24:42 UTC  CROP  P26 P26_c01.jpg scan_box=662,1290,987,1354 size=700x138
2026-12-02 09:25:15 UTC  CROP  P28 P28_c01.jpg scan_box=533,1337,896,1393 size=700x108
2026-12-02 09:25:16 UTC  CROP  P28 P28_c02.jpg scan_box=899,1334,1287,1393 size=700x106
2026-12-02 09:25:16 UTC  CROP  P32 P32_c01.jpg scan_box=478,1442,625,1507 size=700x310
2026-12-02 09:25:16 UTC  CROP  P33 P33_c01.jpg scan_box=530,1509,973,1572 size=700x100
2026-12-02 09:25:16 UTC  CROP  P35 P35_c01.jpg scan_box=301,1580,991,1663 size=700x84
2026-12-02 09:25:16 UTC  CROP  P36 P36_c01.jpg scan_box=1233,1575,1600,1737 size=700x309
2026-12-02 09:25:16 UTC  CROP  P37 P37_c01.jpg scan_box=303,1739,605,1807 size=700x158
2026-12-02 09:25:16 UTC  CROP  P38 P38_c01.jpg scan_box=949,1749,1155,1813 size=700x217
2026-12-02 09:25:17 UTC  CROP  P41 P41_c01.jpg scan_box=299,1879,612,1943 size=700x143
2026-12-02 09:25:17 UTC  CROP  P42 P42_c01.jpg scan_box=1426,1824,1697,1940 size=700x300
2026-12-02 09:25:17 UTC  CROP  P43 P43_c01.jpg scan_box=1592,1886,1679,1944 size=700x467 on=G05
2026-12-02 09:25:17 UTC  CROP  P44 P44_c01.jpg scan_box=476,1930,828,2026 size=700x191
2026-12-02 09:25:17 UTC  CROP  P45 P45_c01.jpg scan_box=760,1964,823,2017 size=700x589 on=G06
2026-12-02 09:25:17 UTC  CROP  P48 P48_c01.jpg scan_box=1493,2100,1610,2152 size=700x311
2026-12-02 09:25:18 UTC  CROP  P49 P49_c01.jpg scan_box=26,1353,265,1672 size=524x700 on=G04
2026-12-02 09:25:18 UTC  CROP  P50 P50_c01.jpg scan_box=43,2128,181,2227 size=700x502 on=page.jpg
2026-12-02 09:25:18 UTC  CROP  P09 P09_c03.jpg scan_box=1243,631,1369,695 size=700x356 on=G01
2026-12-02 09:26:47 UTC  READINGS  places=34 letters=67 seen_sha256=21bf26020d8b63d893ffbbde554b3537998d60d475759bb107074f86e7c81d64
2026-12-02 09:28:51 UTC  CROP  P21 P21_c01.jpg scan_box=723,1001,1223,1059 size=700x81 on=G03
2026-12-02 09:28:51 UTC  CROP  P28 P28_c03.jpg scan_box=662,1322,780,1388 size=700x392 on=G04
2026-12-02 09:28:51 UTC  CROP  X01 X01_c01.jpg scan_box=1233,1882,1609,1955 size=700x136 on=G05
2026-12-02 09:29:26 UTC  CROP  X02 X02_c01.jpg scan_box=1428,1815,1707,1945 size=700x326 on=G05
2026-12-02 09:31:32 UTC  APPLY  places=34 changed=17 page_sha256=f34e2e84578edab1cd8e7e682e7819229b543a9abf132c488716249869d988c2 answers_sha256=f1478717b43a6f55174ef81086d472931ac14efaf213432215d80525e58c3b8a unknown_commands=0
2026-12-02 09:31:32 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:31:45 UTC  CROP  X03 X03_c01.jpg scan_box=934,1952,1104,2024 size=700x296 on=G05
2026-12-02 09:31:46 UTC  APPLY  places=34 changed=17 page_sha256=f34e2e84578edab1cd8e7e682e7819229b543a9abf132c488716249869d988c2 answers_sha256=f1478717b43a6f55174ef81086d472931ac14efaf213432215d80525e58c3b8a unknown_commands=0
2026-12-02 09:31:46 UTC  DONE  all conditions hold
2026-12-02 09:46:03 UTC  APPLY  places=34 changed=17 page_sha256=f34e2e84578edab1cd8e7e682e7819229b543a9abf132c488716249869d988c2 answers_sha256=6420133ef6b4da55d160fe328523d30cb82beda650d555fe90299c7b3638806f unknown_commands=0
2026-12-02 09:46:03 UTC  DONE  all conditions hold
2026-12-02 09:53:05 UTC  DONE  all conditions hold
```
