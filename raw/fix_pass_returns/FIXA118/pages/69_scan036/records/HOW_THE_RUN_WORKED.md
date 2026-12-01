# How the run worked: FIXA118_69_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_036

Page: cote 69, scan 36. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:08:57 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=0
2026-12-01 11:09:19 UTC  CROP  P01 P01_c01.jpg scan_box=294,51,925,129 size=700x87 on=page.jpg
2026-12-01 11:09:19 UTC  CROP  P02 P02_c01.jpg scan_box=880,239,1338,328 size=700x136 on=page.jpg
2026-12-01 11:09:19 UTC  CROP  P03 P03_c01.jpg scan_box=519,302,962,454 size=700x240 on=page.jpg
2026-12-01 11:09:19 UTC  CROP  P04 P04_c01.jpg scan_box=611,464,1331,553 size=700x87 on=page.jpg
2026-12-01 11:09:19 UTC  CROP  P05 P05_c01.jpg scan_box=1100,566,1355,641 size=700x206 on=G02
2026-12-01 11:09:19 UTC  CROP  P06 P06_c01.jpg scan_box=331,638,662,729 size=700x192 on=G02
2026-12-01 11:09:34 UTC  CROP  P07 P07_c01.jpg scan_box=837,663,1084,743 size=700x227
2026-12-01 11:09:34 UTC  CROP  P08 P08_c01.jpg scan_box=1106,668,1354,735 size=700x189
2026-12-01 11:09:34 UTC  CROP  P09 P09_c01.jpg scan_box=334,759,597,824 size=700x173
2026-12-01 11:09:34 UTC  CROP  P10 P10_c01.jpg scan_box=601,841,650,895 size=635x700
2026-12-01 11:09:34 UTC  CROP  P11 P11_c01.jpg scan_box=688,813,811,904 size=700x518
2026-12-01 11:09:35 UTC  CROP  P12 P12_c01.jpg scan_box=877,906,962,971 size=700x535 on=G02
2026-12-01 11:09:35 UTC  CROP  P13 P13_c01.jpg scan_box=1016,899,1306,976 size=700x186 on=G02
2026-12-01 11:09:51 UTC  CROP  P14 P14_c01.jpg scan_box=1232,1009,1329,1058 size=700x354
2026-12-01 11:09:51 UTC  CROP  P15 P15_c01.jpg scan_box=646,1098,744,1161 size=700x450
2026-12-01 11:09:51 UTC  CROP  P16 P16_c01.jpg scan_box=886,1043,997,1104 size=700x385
2026-12-01 11:09:51 UTC  CROP  P19 P19_c01.jpg scan_box=336,1453,469,1518 size=700x342
2026-12-01 11:09:51 UTC  CROP  P20 P20_c01.jpg scan_box=716,1579,1031,1648 size=700x153
2026-12-01 11:09:51 UTC  CROP  P21 P21_c01.jpg scan_box=1099,1571,1421,1647 size=700x165
2026-12-01 11:09:51 UTC  CROP  P23 P23_c01.jpg scan_box=449,1870,1349,1981 size=700x86 on=page.jpg
2026-12-01 11:10:05 UTC  CROP  P23 P23_c02.jpg scan_box=855,1900,1124,2037 size=700x357 on=page.jpg
2026-12-01 11:10:05 UTC  CROP  P23 P23_c03.jpg scan_box=1161,1867,1360,2022 size=700x545 on=page.jpg
2026-12-01 11:10:05 UTC  CROP  P24 P24_c01.jpg scan_box=339,2029,660,2114 size=700x185 on=page.jpg
2026-12-01 11:10:05 UTC  CROP  P17 P17_c01.jpg scan_box=1019,1160,1274,1231 size=700x195 on=G03
2026-12-01 11:10:05 UTC  CROP  P18 P18_c01.jpg scan_box=321,1333,556,1403 size=700x209 on=G03
2026-12-01 11:10:05 UTC  CROP  P01 P01_c02.jpg scan_box=611,62,730,122 size=700x353 on=page.jpg
2026-12-01 11:10:45 UTC  READINGS  places=24 letters=40 seen_sha256=c4f390ee8e3386a70e4ae8e55593610312d129072962071cd7764ec3d61648a0
2026-12-01 11:11:15 UTC  CROP  P24 P24_c02.jpg scan_box=350,2036,464,2096 size=700x368 on=page.jpg
2026-12-01 11:11:15 UTC  CROP  P17 P17_c02.jpg scan_box=1162,1173,1260,1219 size=700x329
2026-12-01 11:11:15 UTC  CROP  P21 P21_c02.jpg scan_box=1306,1569,1379,1636 size=700x642
2026-12-01 11:11:15 UTC  CROP  P22 P22_c01.jpg scan_box=470,1716,700,1809 size=700x283 on=G05
2026-12-01 11:11:15 UTC  CROP  P04 P04_c02.jpg scan_box=766,472,910,565 size=700x452 on=page.jpg
2026-12-01 11:11:15 UTC  CROP  P03 P03_c02.jpg scan_box=556,317,807,446 size=700x360 on=page.jpg
2026-12-01 11:12:15 UTC  APPLY  places=24 changed=7 page_sha256=aaa9ed692fe4bee7ae43ee7bc4e30db7059c0c840aacf91cda5980b122019f3a answers_sha256=6bdbea33fb0a6770f1e6a76ea79af344e6f9cc32838452f5b43d0b528845ee9b unknown_commands=0
2026-12-01 11:12:27 UTC  DONE  all conditions hold
2026-12-01 11:50:22 UTC  DONE  all conditions hold
```
