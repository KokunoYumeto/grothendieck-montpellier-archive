# How the run worked: Q157x5_97_157-5_515

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_97_157-5_515

Page: cote 157-5, scan 515. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 6 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:35 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=47
2026-12-03 15:43:14 UTC  CROP  P01 P01_c01.jpg scan_box=1177,83,1357,155 size=700x280
2026-12-03 15:43:14 UTC  CROP  P10 P10_c01.jpg scan_box=472,514,561,601 size=700x684
2026-12-03 15:43:15 UTC  CROP  P11 P11_c01.jpg scan_box=703,494,1266,586 size=700x114 on=G01
2026-12-03 15:43:15 UTC  CROP  P13 P13_c01.jpg scan_box=365,803,689,901 size=700x212
2026-12-03 15:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=477,1021,765,1095 size=700x180
2026-12-03 15:43:15 UTC  CROP  P21 P21_c01.jpg scan_box=779,1112,946,1203 size=700x381
2026-12-03 15:43:16 UTC  CROP  P26 P26_c01.jpg scan_box=1422,1189,1585,1266 size=700x331
2026-12-03 15:43:16 UTC  CROP  P28 P28_c01.jpg scan_box=348,1302,586,1387 size=700x250
2026-12-03 15:43:16 UTC  CROP  P33 P33_c01.jpg scan_box=1401,1250,1653,1338 size=700x244
2026-12-03 15:43:17 UTC  CROP  P36 P36_c01.jpg scan_box=221,1542,792,1659 size=700x143
2026-12-03 15:43:17 UTC  CROP  P43 P43_c01.jpg scan_box=585,2000,874,2067 size=700x162
2026-12-03 15:43:17 UTC  CROP  P43 P43_c02.jpg scan_box=997,1995,1128,2077 size=700x438
2026-12-03 15:43:17 UTC  CROP  P44 P44_c01.jpg scan_box=1240,2118,1396,2204 size=700x386
2026-12-03 15:43:18 UTC  CROP  P46 P46_c01.jpg scan_box=580,2230,706,2283 size=700x294
2026-12-03 15:44:02 UTC  CROP  P26 P26_c02.jpg scan_box=1345,1191,1518,1275 size=700x340
2026-12-03 15:44:47 UTC  READINGS  places=13 letters=13 seen_sha256=11171a563a1ff76b201403c6bf0c5010f7a7ddb63d7876bbe6f8c16de88afca4
2026-12-03 15:46:47 UTC  CROP  X01 X01_c01.jpg scan_box=236,355,386,419 size=700x299 on=G01
2026-12-03 15:46:48 UTC  CROP  X02 X02_c01.jpg scan_box=971,287,1130,376 size=700x392 on=G01
2026-12-03 15:46:48 UTC  CROP  X03 X03_c01.jpg scan_box=1301,660,1489,739 size=700x294 on=G02
2026-12-03 15:48:28 UTC  APPLY  places=13 changed=7 page_sha256=71358320ee8f35a493dddbcca1bff39df0a6d59a7fe52c478ed8e0ad6b99944f answers_sha256=39caba45429ab1f949a136b807397bb7953911dda04d41b77ad678b4bbc599f5 unknown_commands=0
2026-12-03 15:48:28 UTC  DONE  all conditions hold
2026-12-03 16:14:50 UTC  APPLY  places=13 changed=7 page_sha256=778b3880c300f98a6698dffe6dcecb241c0fc2ddc1b1066cea35f40f3f64e683 answers_sha256=327fda75f9915fdc4dc828565e8b5f4e0909839c52ac2bcbeefbc1f2e43b4108 unknown_commands=0
2026-12-03 16:14:50 UTC  DONE  all conditions hold
2026-12-03 16:16:01 UTC  DONE  all conditions hold
2026-12-03 16:18:31 UTC  DONE  all conditions hold
```
