# How the run worked: FIXA89_77_156

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA89_77_156

Page: cote 77, scan 156. Written by tools/done.py from out/progress.log, 2026-12-01 15:09:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:59:01 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=0
2026-12-01 11:00:10 UTC  CROP  P01 P01_c01.jpg scan_box=1296,67,1559,143 size=700x202
2026-12-01 11:00:10 UTC  CROP  P01 P01_c02.jpg scan_box=280,155,408,229 size=700x405
2026-12-01 11:00:11 UTC  CROP  P02 P02_c01.jpg scan_box=527,161,703,243 size=700x326
2026-12-01 11:00:11 UTC  CROP  P02 P02_c02.jpg scan_box=734,161,904,258 size=700x399
2026-12-01 11:00:11 UTC  CROP  P02 P02_c03.jpg scan_box=918,168,1276,274 size=700x207
2026-12-01 11:00:11 UTC  CROP  P03 P03_c01.jpg scan_box=831,514,1043,631 size=700x386
2026-12-01 11:00:12 UTC  CROP  P04 P04_c01.jpg scan_box=1033,474,1299,606 size=700x347
2026-12-01 11:00:12 UTC  CROP  P05 P05_c01.jpg scan_box=964,638,1148,747 size=700x415
2026-12-01 11:00:12 UTC  CROP  P05 P05_c02.jpg scan_box=1213,643,1477,752 size=700x289
2026-12-01 11:00:12 UTC  CROP  P06 P06_c01.jpg scan_box=686,835,899,879 size=700x145
2026-12-01 11:00:12 UTC  CROP  P07 P07_c01.jpg scan_box=294,1063,549,1182 size=700x327
2026-12-01 11:00:12 UTC  CROP  P07 P07_c02.jpg scan_box=519,1048,988,1149 size=700x151
2026-12-01 11:00:12 UTC  CROP  P08 P08_c01.jpg scan_box=1098,1190,1479,1300 size=700x202 on=G03
2026-12-01 11:00:13 UTC  CROP  P09 P09_c01.jpg scan_box=732,1610,1003,1730 size=700x310
2026-12-01 11:00:13 UTC  CROP  P09 P09_c02.jpg scan_box=991,1617,1188,1733 size=700x412
2026-12-01 11:00:13 UTC  CROP  P10 P10_c01.jpg scan_box=367,2038,866,2174 size=700x191 on=page.jpg
2026-12-01 11:00:13 UTC  CROP  P10 P10_c02.jpg scan_box=834,2026,1238,2163 size=700x237 on=page.jpg
2026-12-01 11:00:14 UTC  CROP  P10 P10_c03.jpg scan_box=1197,2038,1509,2170 size=700x296 on=page.jpg
2026-12-01 11:00:56 UTC  CROP  P11 P11_c01.jpg scan_box=19,1703,295,2286 size=331x700 on=page.jpg
2026-12-01 11:00:56 UTC  CROP  P11 P11_c02.jpg scan_box=19,1196,295,1783 size=329x700 on=page.jpg
2026-12-01 11:00:56 UTC  CROP  P11 P11_c03.jpg scan_box=19,1025,295,1281 size=700x649 on=page.jpg
2026-12-01 11:00:56 UTC  CROP  P12 P12_c01.jpg scan_box=35,1699,140,2262 size=131x700
2026-12-01 11:00:56 UTC  CROP  P12 P12_c02.jpg scan_box=107,1643,295,2186 size=242x700
2026-12-01 11:00:56 UTC  CROP  P13 P13_c01.jpg scan_box=1205,1536,1677,1688 size=700x225
2026-12-01 11:00:56 UTC  CROP  P13 P13_c02.jpg scan_box=1205,1663,1677,1803 size=700x208
2026-12-01 11:00:56 UTC  CROP  P13 P13_c03.jpg scan_box=1205,1779,1677,1951 size=700x255
2026-12-01 11:03:58 UTC  CROP  P02 P02_c04.jpg scan_box=1162,163,1274,256 size=700x581
2026-12-01 11:03:58 UTC  CROP  P11 P11_c04.jpg scan_box=11,1990,108,2198 size=326x700 on=page.jpg
2026-12-01 11:03:58 UTC  CROP  P11 P11_c05.jpg scan_box=11,1524,140,1779 size=354x700 on=page.jpg
2026-12-01 11:03:59 UTC  CROP  P11 P11_c06.jpg scan_box=95,1583,200,1879 size=248x700 on=page.jpg
2026-12-01 11:03:59 UTC  CROP  P11 P11_c07.jpg scan_box=163,1276,272,1556 size=272x700 on=page.jpg
2026-12-01 11:03:59 UTC  CROP  P12 P12_c03.jpg scan_box=95,1161,220,1436 size=318x700
2026-12-01 11:03:59 UTC  CROP  P13 P13_c04.jpg scan_box=1241,1623,1497,1684 size=700x167
2026-12-01 11:03:59 UTC  CROP  P13 P13_c05.jpg scan_box=1505,1623,1653,1688 size=700x307
2026-12-01 11:04:00 UTC  CROP  P13 P13_c06.jpg scan_box=1305,1667,1545,1744 size=700x225
2026-12-01 11:04:00 UTC  CROP  P13 P13_c07.jpg scan_box=1241,1863,1645,1955 size=700x159
2026-12-01 11:06:40 UTC  READINGS  places=13 letters=21 seen_sha256=bb29360e1a7924a86653192dcee94262a075fc864f14aa03a5f044373f1df86c
2026-12-01 11:07:30 UTC  CROP  P11 P11_c08.jpg scan_box=155,1149,264,1349 size=382x700 on=page.jpg
2026-12-01 11:07:30 UTC  CROP  P12 P12_c04.jpg scan_box=1261,1540,1489,1624 size=700x258
2026-12-01 11:07:30 UTC  CROP  P13 P13_c08.jpg scan_box=159,1575,232,1871 size=173x700
2026-12-01 15:06:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=10
2026-12-01 15:08:21 UTC  READINGS  places=12 letters=20 seen_sha256=d5bdcf7e28d29a05ff8e90a8a4d00c7290a96a2c7880e67b2ee71833c9a1409d
2026-12-01 15:08:53 UTC  APPLY  places=12 changed=3 page_sha256=119573fe071322d263b28d25fddbae08cd9222022f7fe2919c4752333fcf655d answers_sha256=6044e1f319e1bf831cbd240a010ed328ad2ee514441c17998fd8baf5ba140ed8 unknown_commands=0
2026-12-01 15:09:22 UTC  DONE  all conditions hold
```
