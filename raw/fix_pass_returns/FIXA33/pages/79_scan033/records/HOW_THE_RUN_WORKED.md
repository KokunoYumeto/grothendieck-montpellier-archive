# How the run worked: FIXA33_79_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA33_79_033

Page: cote 79, scan 33. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:58:23 UTC  PLACES  places=22 pictures=7 his=0 placed_by_map=0
2026-12-01 10:59:33 UTC  CROP  P01 P01_c01.jpg scan_box=210,63,509,498 size=481x700 on=page.jpg
2026-12-01 10:59:36 UTC  CROP  P04 P04_c01.jpg scan_box=342,450,393,493 size=700x590
2026-12-01 10:59:40 UTC  CROP  P05 P05_c01.jpg scan_box=290,213,350,249 size=700x420
2026-12-01 10:59:45 UTC  CROP  P07 P07_c01.jpg scan_box=359,254,420,289 size=700x402
2026-12-01 10:59:47 UTC  CROP  P09 P09_c01.jpg scan_box=281,288,347,334 size=700x488
2026-12-01 10:59:49 UTC  CROP  P10 P10_c01.jpg scan_box=732,77,804,133 size=700x544
2026-12-01 10:59:55 UTC  CROP  P11 P11_c01.jpg scan_box=1231,77,1320,147 size=700x551
2026-12-01 10:59:58 UTC  CROP  P12 P12_c01.jpg scan_box=692,202,1002,278 size=700x172
2026-12-01 11:00:00 UTC  CROP  P12 P12_c02.jpg scan_box=1071,198,1628,272 size=700x93
2026-12-01 11:00:02 UTC  CROP  P13 P13_c01.jpg scan_box=699,355,934,424 size=700x206 on=G01
2026-12-01 11:00:04 UTC  CROP  P14 P14_c01.jpg scan_box=399,564,553,758 size=556x700
2026-12-01 11:00:10 UTC  CROP  P15 P15_c01.jpg scan_box=420,807,678,881 size=700x201
2026-12-01 11:00:13 UTC  CROP  P16 P16_c01.jpg scan_box=817,854,1213,934 size=700x141 on=G03
2026-12-01 11:00:15 UTC  CROP  P17 P17_c01.jpg scan_box=1240,886,1566,970 size=700x180 on=G03
2026-12-01 11:00:18 UTC  CROP  P18 P18_c01.jpg scan_box=240,969,797,1061 size=700x116 on=G03
2026-12-01 11:04:18 UTC  CROP  P14 P14_c02.jpg scan_box=107,537,187,629 size=609x700 on=page.jpg
2026-12-01 11:04:19 UTC  CROP  P14 P14_c03.jpg scan_box=703,537,1181,649 size=700x164 on=page.jpg
2026-12-01 11:04:19 UTC  CROP  P19 P19_c01.jpg scan_box=1447,1018,1571,1102 size=700x474
2026-12-01 11:04:20 UTC  CROP  P19 P19_c02.jpg scan_box=139,1313,919,1469 size=700x140 on=page.jpg
2026-12-01 11:04:20 UTC  CROP  P19 P19_c03.jpg scan_box=345,1321,1213,1501 size=700x145 on=page.jpg
2026-12-01 11:04:20 UTC  CROP  P20 P20_c01.jpg scan_box=1343,1612,1670,1700 size=700x188 on=page.jpg
2026-12-01 11:04:20 UTC  CROP  P21 P21_c01.jpg scan_box=415,1940,672,2147 size=700x564
2026-12-01 11:04:21 UTC  CROP  P21 P21_c02.jpg scan_box=420,2119,711,2206 size=700x209 on=G07
2026-12-01 11:06:19 UTC  READINGS  places=22 letters=36 seen_sha256=bc07a68c2d915763f5041fc37760ed0273fcbea10304cb0eaf2a3459109d7399
2026-12-01 11:06:41 UTC  CROP  P14 P14_c04.jpg scan_box=1043,561,1162,622 size=700x359 on=G01
2026-12-01 11:06:41 UTC  CROP  P14 P14_c05.jpg scan_box=511,632,581,687 size=700x550
2026-12-01 11:06:41 UTC  CROP  P13 P13_c02.jpg scan_box=544,359,621,420 size=700x555 on=G01
2026-12-01 11:06:41 UTC  CROP  P14 P14_c06.jpg scan_box=239,556,324,620 size=700x527 on=G01
2026-12-01 11:06:41 UTC  CROP  P19 P19_c04.jpg scan_box=603,1081,808,1115 size=700x116
2026-12-01 11:06:41 UTC  CROP  P19 P19_c05.jpg scan_box=600,1227,813,1280 size=700x174
2026-12-01 11:06:41 UTC  CROP  P19 P19_c06.jpg scan_box=596,1278,808,1342 size=700x211
2026-12-01 11:06:41 UTC  CROP  P20 P20_c02.jpg scan_box=1363,1612,1531,1692 size=700x333 on=page.jpg
2026-12-01 11:06:41 UTC  CROP  P22 P22_c01.jpg scan_box=1415,2173,1618,2251 size=700x269
2026-12-01 11:07:59 UTC  APPLY  places=22 changed=4 page_sha256=c45fae7ec2e0a16adb1050494c03226a9762fac53a73a21ebf423e60f9936acd answers_sha256=509b03e094b89d989eec67368310f03a743fb717f157c25cfc15dfd7f0c9bed6 unknown_commands=2
2026-12-01 11:08:10 UTC  DONE  all conditions hold
2026-12-01 11:08:28 UTC  APPLY  places=22 changed=4 page_sha256=4865344beea216ad2dd14665b7420baf1c94e0e62511ef92115735fb28bc6bc1 answers_sha256=abb670f1a25c038577a1a36198ff26b03398f782023ae67cbf9c0530d8a49490 unknown_commands=0
2026-12-01 11:08:29 UTC  DONE  all conditions hold
2026-12-01 15:38:12 UTC  DONE  all conditions hold
```
