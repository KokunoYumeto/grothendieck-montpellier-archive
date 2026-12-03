# How the run worked: Q34_06_34_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_06_34_070

Page: cote 34, scan 70. Written by tools/done.py from out/progress.log, 2026-12-03 12:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:06:03 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=19
2026-12-03 12:07:12 UTC  CROP  P01 P01_c01.jpg scan_box=311,99,742,198 size=700x161
2026-12-03 12:07:12 UTC  CROP  P01 P01_c02.jpg scan_box=1323,15,1653,146 size=700x278
2026-12-03 12:07:13 UTC  CROP  P02 P02_c01.jpg scan_box=580,292,746,434 size=700x599
2026-12-03 12:07:13 UTC  CROP  P05 P05_c01.jpg scan_box=315,454,843,530 size=700x101
2026-12-03 12:07:13 UTC  CROP  P07 P07_c01.jpg scan_box=718,542,1267,617 size=700x96
2026-12-03 12:07:13 UTC  CROP  P09 P09_c01.jpg scan_box=295,721,1074,835 size=700x102
2026-12-03 12:07:13 UTC  CROP  P10 P10_c01.jpg scan_box=437,825,790,1037 size=700x420
2026-12-03 12:07:13 UTC  CROP  P10 P10_c02.jpg scan_box=809,833,1053,1041 size=700x597
2026-12-03 12:07:13 UTC  CROP  P10 P10_c03.jpg scan_box=1105,825,1421,1027 size=700x447
2026-12-03 12:07:14 UTC  CROP  P11 P11_c01.jpg scan_box=391,1027,594,1083 size=700x193
2026-12-03 12:07:14 UTC  CROP  P12 P12_c01.jpg scan_box=516,1045,722,1133 size=700x299
2026-12-03 12:07:14 UTC  CROP  P13 P13_c01.jpg scan_box=709,1026,1134,1113 size=700x143
2026-12-03 12:07:14 UTC  CROP  P14 P14_c01.jpg scan_box=606,1135,1095,1230 size=700x136 on=G03
2026-12-03 12:07:14 UTC  CROP  P15 P15_c01.jpg scan_box=1012,1196,1404,1283 size=700x155
2026-12-03 12:07:14 UTC  CROP  P16 P16_c01.jpg scan_box=284,1235,1110,1322 size=700x74
2026-12-03 12:07:15 UTC  CROP  P17 P17_c01.jpg scan_box=592,1326,758,1411 size=700x358
2026-12-03 12:07:15 UTC  CROP  P19 P19_c01.jpg scan_box=1031,1739,1254,1839 size=700x314
2026-12-03 12:07:15 UTC  CROP  P19 P19_c02.jpg scan_box=999,2013,1591,2118 size=700x124
2026-12-03 12:07:15 UTC  CROP  P20 P20_c01.jpg scan_box=13,1303,297,1700 size=501x700 on=G05
2026-12-03 12:07:15 UTC  CROP  P20 P20_c02.jpg scan_box=16,1651,335,2137 size=459x700 on=G05
2026-12-03 12:08:30 UTC  CROP  P01 P01_c03.jpg scan_box=575,100,1186,198 size=700x112
2026-12-03 12:09:07 UTC  CROP  P20 P20_c03.jpg scan_box=1,1484,329,1883 size=575x700 on=G05
2026-12-03 12:09:41 UTC  READINGS  places=19 letters=38 seen_sha256=c58d43924b7b0e6b0ce9b44e6d2e395cc0b68141031042a85b8232c9967de521
2026-12-03 12:11:11 UTC  CROP  X01 X01_c01.jpg scan_box=1065,1187,1389,1283 size=700x207 on=G04
2026-12-03 12:13:41 UTC  APPLY  places=19 changed=4 page_sha256=11257842075ee09bd0410ad368bc49af5181920e12a4890c4d11c460b4d80e55 answers_sha256=d5be8dcc7b533c544361794a9eb322ff81488b351c7a72d0cb33bf1339daff37 unknown_commands=0
2026-12-03 12:13:41 UTC  DONE  all conditions hold
```
