# How the run worked: Q56_02_56_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_02_56_025

Page: cote 56, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:39 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=25
2026-12-02 12:44:31 UTC  CROP  P01 P01_c01.jpg scan_box=255,142,427,199 size=700x232 on=G01
2026-12-02 12:44:31 UTC  CROP  P02 P02_c01.jpg scan_box=973,212,1622,270 size=700x63 on=G01
2026-12-02 12:44:32 UTC  CROP  P03 P03_c01.jpg scan_box=568,289,912,342 size=700x108 on=G01
2026-12-02 12:44:32 UTC  CROP  P04 P04_c01.jpg scan_box=253,346,483,414 size=700x207 on=G01
2026-12-02 12:44:32 UTC  CROP  P06 P06_c01.jpg scan_box=800,429,1326,485 size=700x75 on=G02
2026-12-02 12:44:32 UTC  CROP  P07 P07_c01.jpg scan_box=1287,585,1469,648 size=700x242 on=G02
2026-12-02 12:44:32 UTC  CROP  P08 P08_c01.jpg scan_box=1636,592,1686,650 size=603x700 on=page.jpg
2026-12-02 12:44:33 UTC  CROP  P09 P09_c01.jpg scan_box=971,726,1035,783 size=700x623 on=G02
2026-12-02 12:44:33 UTC  CROP  P10 P10_c01.jpg scan_box=1408,724,1522,788 size=700x393 on=G02
2026-12-02 12:44:33 UTC  CROP  P11 P11_c01.jpg scan_box=913,799,1018,857 size=700x387 on=G03
2026-12-02 12:44:34 UTC  CROP  P12 P12_c01.jpg scan_box=1189,867,1291,920 size=700x364 on=G03
2026-12-02 12:44:34 UTC  CROP  P13 P13_c01.jpg scan_box=254,940,366,992 size=700x325 on=G03
2026-12-02 12:44:34 UTC  CROP  P14 P14_c01.jpg scan_box=1351,933,1665,1001 size=700x152 on=G03
2026-12-02 12:44:34 UTC  CROP  P16 P16_c01.jpg scan_box=1247,1028,1385,1082 size=700x274 on=G03
2026-12-02 12:44:35 UTC  CROP  P18 P18_c01.jpg scan_box=1505,1104,1620,1155 size=700x310 on=G04
2026-12-02 12:44:35 UTC  CROP  P20 P20_c01.jpg scan_box=1243,1325,1293,1383 size=603x700 on=G04
2026-12-02 12:44:35 UTC  CROP  P22 P22_c01.jpg scan_box=1231,1398,1295,1489 size=492x700 on=G04
2026-12-02 12:44:35 UTC  CROP  P23 P23_c01.jpg scan_box=994,1508,1671,1561 size=700x55 on=G05
2026-12-02 12:44:36 UTC  CROP  P25 P25_c01.jpg scan_box=829,1887,942,1960 size=700x452 on=G06
2026-12-02 12:44:36 UTC  CROP  X01 X01_c01.jpg scan_box=249,1025,578,1085 size=700x128 on=G03
2026-12-02 12:44:36 UTC  CROP  X02 X02_c01.jpg scan_box=249,1253,579,1310 size=700x121 on=G04
2026-12-02 12:45:58 UTC  READINGS  places=19 letters=38 seen_sha256=adb8a27e5340b8b62ed482269e31a1cd8e2ebfac91581bf10cf79983b8d63529
2026-12-02 12:46:51 UTC  CROP  P01 P01_c02.jpg scan_box=1571,11,1678,96 size=700x556 on=page.jpg
2026-12-02 12:50:11 UTC  APPLY  places=19 changed=7 page_sha256=e5f7633eb4111f530310c67e65c6576924cc8e5e597dd341072c5bf5f49b992c answers_sha256=bcbe0c67d21e410cfe8dcafd0376196e64819ca695d04db2d2bdead4c5d61a71 unknown_commands=0
2026-12-02 12:50:11 UTC  DONE  all conditions hold
2026-12-02 13:07:12 UTC  DONE  all conditions hold
```
