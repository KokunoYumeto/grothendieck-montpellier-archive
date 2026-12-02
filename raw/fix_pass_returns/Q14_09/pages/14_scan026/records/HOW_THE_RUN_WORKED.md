# How the run worked: Q14_09_14_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_09_14_026

Page: cote 14, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: P19 (none (G03 x0.82)).

## The log

```
2026-12-02 11:45:12 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=25
2026-12-02 11:46:37 UTC  CROP  P04 P04_c01.jpg scan_box=1249,167,1434,260 size=700x352 on=G01
2026-12-02 11:46:37 UTC  CROP  P06 P06_c01.jpg scan_box=1226,407,1548,497 size=700x196 on=G01
2026-12-02 11:46:38 UTC  CROP  P07 P07_c01.jpg scan_box=307,495,623,588 size=700x206 on=G01
2026-12-02 11:46:38 UTC  CROP  P09 P09_c01.jpg scan_box=249,648,884,770 size=700x134 on=G02
2026-12-02 11:46:38 UTC  CROP  P09 P09_c02.jpg scan_box=903,627,1598,743 size=700x117 on=G02
2026-12-02 11:46:38 UTC  CROP  P10 P10_c01.jpg scan_box=420,793,532,878 size=700x531 on=G02
2026-12-02 11:46:39 UTC  CROP  P11 P11_c01.jpg scan_box=628,780,721,867 size=700x655 on=G02
2026-12-02 11:46:39 UTC  CROP  P12 P12_c01.jpg scan_box=884,756,1212,873 size=700x250 on=G02
2026-12-02 11:46:39 UTC  CROP  P14 P14_c01.jpg scan_box=458,1130,1043,1223 size=700x111 on=G03
2026-12-02 11:46:40 UTC  CROP  P14 P14_c02.jpg scan_box=1093,1123,1587,1222 size=700x140 on=G03
2026-12-02 11:46:40 UTC  CROP  P16 P16_c01.jpg scan_box=722,1302,1502,1398 size=700x86 on=G03
2026-12-02 11:46:40 UTC  CROP  P17 P17_c01.jpg scan_box=438,1440,768,1524 size=700x178 on=G03
2026-12-02 11:46:41 UTC  CROP  P18 P18_c01.jpg scan_box=1356,1407,1565,1508 size=700x338 on=G03
2026-12-02 11:46:41 UTC  CROP  P21 P21_c01.jpg scan_box=1386,1572,1668,1650 size=700x194 on=G04
2026-12-02 11:46:41 UTC  CROP  P22 P22_c01.jpg scan_box=1095,1737,1471,1845 size=700x201 on=G04
2026-12-02 11:46:41 UTC  CROP  P23 P23_c01.jpg scan_box=541,1958,856,2039 size=700x180 on=G05
2026-12-02 11:46:42 UTC  CROP  P24 P24_c01.jpg scan_box=292,2033,426,2133 size=700x522 on=G05
2026-12-02 11:46:42 UTC  CROP  P25 P25_c01.jpg scan_box=1280,2062,1645,2139 size=700x148 on=G05
2026-12-02 11:46:42 UTC  CROP  P26 P26_c01.jpg scan_box=24,643,245,822 size=700x567 on=G02
2026-12-02 11:46:42 UTC  CROP  X01 X01_c01.jpg scan_box=26,1599,300,1827 size=700x582 on=G04
2026-12-02 11:49:11 UTC  CROP  P16 P16_c02.jpg scan_box=1206,1308,1454,1394 size=700x243 on=G03
2026-12-02 11:49:41 UTC  READINGS  places=18 letters=36 seen_sha256=1b2d1866ff2755a6f40a80d48aa1ccbf5214237a1fbd83083f4612d92228d986
2026-12-02 11:50:41 UTC  CROP  X02 X02_c01.jpg scan_box=324,1595,417,1645 size=700x376 on=G04
2026-12-02 11:52:58 UTC  CROP  X03 X03_c01.jpg scan_box=1402,1433,1566,1507 size=700x316 on=G03
2026-12-02 11:54:37 UTC  APPLY  places=18 changed=19 page_sha256=66067dcddda53ae314efad5501bebb5a83d3d40aa6b81c94cd202a7f2305819f answers_sha256=bce6a88de41680c740e0912625df7d81b5839c138e5bdb124f979bf59cae4985 unknown_commands=0
2026-12-02 11:54:37 UTC  DONE  all conditions hold
2026-12-02 12:10:35 UTC  DONE  all conditions hold
```
