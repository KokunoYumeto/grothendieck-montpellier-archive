# How the run worked: Q161x3_09_161-3_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_09_161-3_054

Page: cote 161-3, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:36 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=30
2026-12-02 09:31:01 UTC  CROP  P01 P01_c01.jpg scan_box=494,31,562,106 size=635x700 on=G01
2026-12-02 09:31:01 UTC  CROP  P04 P04_c01.jpg scan_box=1281,248,1650,310 size=700x118 on=G02
2026-12-02 09:31:01 UTC  CROP  P05 P05_c01.jpg scan_box=779,299,1011,389 size=700x272 on=G02
2026-12-02 09:31:01 UTC  CROP  P06 P06_c01.jpg scan_box=1162,297,1236,368 size=700x672 on=G02
2026-12-02 09:31:02 UTC  CROP  P09 P09_c01.jpg scan_box=979,453,1097,515 size=700x368 on=G02
2026-12-02 09:31:02 UTC  CROP  P11 P11_c01.jpg scan_box=1067,540,1291,618 size=700x244 on=G03
2026-12-02 09:31:02 UTC  CROP  P12 P12_c01.jpg scan_box=1298,556,1471,617 size=700x247 on=G03
2026-12-02 09:31:02 UTC  CROP  P13 P13_c01.jpg scan_box=841,620,1373,716 size=700x126 on=G03
2026-12-02 09:31:02 UTC  CROP  P14 P14_c01.jpg scan_box=945,702,1148,774 size=700x248 on=G03
2026-12-02 09:31:02 UTC  CROP  P15 P15_c01.jpg scan_box=472,807,674,890 size=700x288 on=G03
2026-12-02 09:31:02 UTC  CROP  P16 P16_c01.jpg scan_box=1007,745,1321,845 size=700x223 on=G03
2026-12-02 09:31:03 UTC  CROP  P17 P17_c01.jpg scan_box=1344,757,1715,874 size=700x221 on=G03
2026-12-02 09:31:03 UTC  CROP  P18 P18_c01.jpg scan_box=167,908,356,1014 size=700x393 on=G03
2026-12-02 09:31:03 UTC  CROP  P19 P19_c01.jpg scan_box=626,830,1412,907 size=700x69 on=G03
2026-12-02 09:31:03 UTC  CROP  P20 P20_c01.jpg scan_box=147,1033,391,1140 size=700x307 on=G04
2026-12-02 09:31:03 UTC  CROP  P21 P21_c01.jpg scan_box=429,1115,539,1206 size=700x579 on=G04
2026-12-02 09:31:03 UTC  CROP  P22 P22_c01.jpg scan_box=1429,1156,1647,1229 size=700x234 on=G04
2026-12-02 09:31:03 UTC  CROP  P23 P23_c01.jpg scan_box=875,1295,1063,1375 size=700x298 on=G05
2026-12-02 09:31:04 UTC  CROP  P24 P24_c01.jpg scan_box=974,1342,1111,1395 size=700x271 on=G05
2026-12-02 09:31:04 UTC  CROP  P26 P26_c01.jpg scan_box=1482,1270,1704,1362 size=700x290 on=G05
2026-12-02 09:31:04 UTC  CROP  P28 P28_c01.jpg scan_box=487,1450,737,1530 size=700x224 on=G05
2026-12-02 09:31:04 UTC  CROP  P29 P29_c01.jpg scan_box=681,1527,896,1599 size=700x234 on=G05
2026-12-02 09:31:04 UTC  CROP  P30 P30_c01.jpg scan_box=323,1607,464,1672 size=700x323 on=G05
2026-12-02 09:31:04 UTC  CROP  P31 P31_c01.jpg scan_box=1023,1453,1408,1557 size=700x189 on=G05
2026-12-02 09:31:04 UTC  CROP  P31 P31_c02.jpg scan_box=1400,1459,1714,1579 size=700x268 on=G05
2026-12-02 09:32:37 UTC  CROP  P17 P17_c02.jpg scan_box=1407,822,1716,949 size=700x288 on=G04
2026-12-02 09:32:37 UTC  CROP  X01 X01_c01.jpg scan_box=1472,1285,1530,1346 size=666x700 on=G05
2026-12-02 09:32:37 UTC  CROP  X02 X02_c01.jpg scan_box=1340,440,1559,519 size=700x253 on=G02
2026-12-02 09:32:59 UTC  CROP  X01 X01_c02.jpg scan_box=1512,1288,1562,1347 size=593x700 on=G05
2026-12-02 09:33:45 UTC  READINGS  places=24 letters=48 seen_sha256=1c5329fef8beffd7bd887278bfb4210c5f7e5579b14965ac2daa5617ac9d0982
2026-12-02 09:38:28 UTC  APPLY  places=24 changed=11 page_sha256=de02d95159f1724daa471ff09cb97c45ffbbe561e761dcbda39f47f2d1af8fd2 answers_sha256=eefef5955c2c14caec321cb5232c18487160dcacdb6ab3990c8e0d422e69dc19 unknown_commands=0
2026-12-02 09:38:28 UTC  DONE  all conditions hold
2026-12-02 09:40:04 UTC  DONE  all conditions hold
```
