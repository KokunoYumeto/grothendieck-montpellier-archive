# How the run worked: Q46_06_46_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_06_46_083

Page: cote 46, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: X04 (none (G03 x0.90)).

## The log

```
2026-12-03 15:17:10 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-03 15:19:49 UTC  CROP  P01 P01_c01.jpg scan_box=632,15,1224,80 size=700x77
2026-12-03 15:19:50 UTC  CROP  P02 P02_c01.jpg scan_box=275,107,404,233 size=700x684
2026-12-03 15:19:50 UTC  CROP  P03 P03_c01.jpg scan_box=1085,143,1323,234 size=700x268
2026-12-03 15:19:50 UTC  CROP  P04 P04_c01.jpg scan_box=269,230,354,308 size=700x642
2026-12-03 15:19:50 UTC  CROP  P05 P05_c01.jpg scan_box=541,310,919,432 size=700x226
2026-12-03 15:19:50 UTC  CROP  P05 P05_c02.jpg scan_box=1100,303,1323,407 size=700x326
2026-12-03 15:19:51 UTC  CROP  P06 P06_c01.jpg scan_box=1155,591,1657,697 size=700x148
2026-12-03 15:19:51 UTC  CROP  P08 P08_c01.jpg scan_box=635,835,1061,971 size=700x223
2026-12-03 15:19:51 UTC  CROP  P09 P09_c01.jpg scan_box=794,923,986,1018 size=700x346
2026-12-03 15:19:51 UTC  CROP  P10 P10_c01.jpg scan_box=431,1100,663,1171 size=700x214
2026-12-03 15:19:52 UTC  CROP  P11 P11_c01.jpg scan_box=1135,1168,1323,1248 size=700x298
2026-12-03 15:19:52 UTC  CROP  P12 P12_c01.jpg scan_box=708,1260,1217,1358 size=700x135
2026-12-03 15:19:52 UTC  CROP  P13 P13_c01.jpg scan_box=577,1363,904,1428 size=700x139
2026-12-03 15:19:52 UTC  CROP  P13 P13_c02.jpg scan_box=1056,1345,1245,1403 size=700x215
2026-12-03 15:19:53 UTC  CROP  P14 P14_c01.jpg scan_box=1076,1389,1249,1456 size=700x271
2026-12-03 15:19:53 UTC  CROP  P16 P16_c01.jpg scan_box=882,1620,1131,1696 size=700x214
2026-12-03 15:19:53 UTC  CROP  P18 P18_c01.jpg scan_box=373,1995,539,2059 size=700x270
2026-12-03 15:19:53 UTC  CROP  P19 P19_c01.jpg scan_box=906,1953,1108,2043 size=700x312
2026-12-03 15:19:53 UTC  CROP  P20 P20_c01.jpg scan_box=1052,2029,1284,2106 size=700x232
2026-12-03 15:19:54 UTC  CROP  P21 P21_c01.jpg scan_box=1331,743,1674,872 size=700x263 on=G02
2026-12-03 15:19:54 UTC  CROP  P22 P22_c01.jpg scan_box=1298,866,1681,961 size=700x174 on=G02
2026-12-03 15:22:02 UTC  CROP  P03 P03_c02.jpg scan_box=410,134,484,204 size=700x662
2026-12-03 15:22:27 UTC  READINGS  places=19 letters=31 seen_sha256=ff70201920194c9ec5f6cf024eba91b34d4b96826adcc06a653ddd8fcf4b91fd
2026-12-03 15:25:03 UTC  CROP  P09 P09_c02.jpg scan_box=1056,921,1216,1005 size=700x368
2026-12-03 15:25:50 UTC  CROP  X01 X01_c01.jpg scan_box=1072,1383,1187,1458 size=700x457 on=G03
2026-12-03 15:25:51 UTC  CROP  X02 X02_c01.jpg scan_box=1153,140,1271,230 size=700x534 on=G01
2026-12-03 15:25:51 UTC  CROP  X03 X03_c01.jpg scan_box=1234,1387,1409,1465 size=700x312 on=G03
2026-12-03 15:28:09 UTC  APPLY-STOPPED  out/extra.tsv, row 4: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 15:28:48 UTC  APPLY  places=19 changed=18 page_sha256=7cde3884318b5e5ed3844bccba38f2f8ffa7413dbe4063d180c2b2b3a8417654 answers_sha256=95ddff329a44e192755390ab4298ddda826ba992d15d05be45f664ecdf4e8650 unknown_commands=0
2026-12-03 15:28:57 UTC  DONE  all conditions hold
```
