# How the run worked: Q156x9_03_156-9_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_03_156-9_013

Page: cote 156-9, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 12:35:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 12 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 9 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 26 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:30:00 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=34
2026-12-03 12:31:10 UTC  CROP  P01 P01_c01.jpg scan_box=1162,143,1411,234 size=700x256
2026-12-03 12:31:10 UTC  CROP  P02 P02_c01.jpg scan_box=817,375,1316,488 size=700x159
2026-12-03 12:31:11 UTC  CROP  P05 P05_c01.jpg scan_box=551,473,824,562 size=700x228
2026-12-03 12:31:11 UTC  CROP  P06 P06_c01.jpg scan_box=1267,463,1566,557 size=700x220
2026-12-03 12:31:11 UTC  CROP  P07 P07_c01.jpg scan_box=1173,562,1436,623 size=700x162
2026-12-03 12:31:12 UTC  CROP  P08 P08_c01.jpg scan_box=288,654,822,755 size=700x132
2026-12-03 12:31:12 UTC  CROP  P10 P10_c01.jpg scan_box=933,729,1026,808 size=700x595
2026-12-03 12:31:13 UTC  CROP  P11 P11_c01.jpg scan_box=481,846,742,943 size=700x260
2026-12-03 12:31:13 UTC  CROP  P11 P11_c02.jpg scan_box=841,838,1115,923 size=700x217
2026-12-03 12:31:13 UTC  CROP  P12 P12_c01.jpg scan_box=281,977,416,1061 size=700x436
2026-12-03 12:31:14 UTC  CROP  P13 P13_c01.jpg scan_box=746,940,820,1010 size=700x662
2026-12-03 12:31:14 UTC  CROP  P14 P14_c01.jpg scan_box=1173,921,1339,1002 size=700x342
2026-12-03 12:31:15 UTC  CROP  P15 P15_c01.jpg scan_box=243,1142,671,1267 size=700x204
2026-12-03 12:31:15 UTC  CROP  P16 P16_c01.jpg scan_box=658,1204,1301,1329 size=700x136
2026-12-03 12:31:15 UTC  CROP  P17 P17_c01.jpg scan_box=766,1334,1137,1415 size=700x153
2026-12-03 12:31:16 UTC  CROP  P20 P20_c01.jpg scan_box=236,1676,366,1757 size=700x436
2026-12-03 12:31:16 UTC  CROP  P21 P21_c01.jpg scan_box=598,1588,1168,1677 size=700x109
2026-12-03 12:31:17 UTC  CROP  P24 P24_c01.jpg scan_box=1412,1666,1651,1755 size=700x261
2026-12-03 12:31:17 UTC  CROP  P27 P27_c01.jpg scan_box=357,1926,808,2010 size=700x130
2026-12-03 12:31:17 UTC  CROP  P28 P28_c01.jpg scan_box=861,1859,944,1966 size=543x700
2026-12-03 12:31:18 UTC  CROP  P29 P29_c01.jpg scan_box=1241,1853,1507,1959 size=700x279
2026-12-03 12:31:18 UTC  CROP  P30 P30_c01.jpg scan_box=474,1965,885,2061 size=700x164
2026-12-03 12:31:19 UTC  CROP  P31 P31_c01.jpg scan_box=730,1994,878,2073 size=700x374
2026-12-03 12:31:19 UTC  CROP  P32 P32_c01.jpg scan_box=1351,2062,1611,2153 size=700x245
2026-12-03 12:31:19 UTC  CROP  P33 P33_c01.jpg scan_box=890,2140,1277,2230 size=700x163
2026-12-03 12:31:20 UTC  CROP  P34 P34_c01.jpg scan_box=820,2241,1592,2337 size=700x87
2026-12-03 12:31:20 UTC  CROP  P35 P35_c01.jpg scan_box=15,808,590,1239 size=700x525 on=page.jpg
2026-12-03 12:32:43 UTC  READINGS  places=27 letters=47 seen_sha256=6f87bbd40c0247733acfc0a3466889d4dfdcdcca61aabdc2fe9a52ea4af32b33
2026-12-03 12:33:37 UTC  CROP  P25 P25_c01.jpg scan_box=844,1799,1079,1881 size=700x244
2026-12-03 12:33:37 UTC  CROP  P30 P30_c02.jpg scan_box=363,1957,742,2106 size=700x275
2026-12-03 12:33:37 UTC  CROP  P34 P34_c02.jpg scan_box=411,2253,1067,2343 size=700x96
2026-12-03 12:33:38 UTC  CROP  P34 P34_c03.jpg scan_box=1082,2240,1594,2322 size=700x112
2026-12-03 12:34:34 UTC  CROP  X01 X01_c01.jpg scan_box=666,972,730,1015 size=700x470 on=G03
2026-12-03 12:35:47 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:35:56 UTC  APPLY  places=27 changed=15 page_sha256=9e00c7a982544efd9b0354276ae68672ae448a0c747aa8abff80df1c18fa91dd answers_sha256=d7e061103e5ebfec33c4242931dcc6fefda796f7eeff98c6ea60568273bc48f5 unknown_commands=0
2026-12-03 12:35:56 UTC  DONE  all conditions hold
```
