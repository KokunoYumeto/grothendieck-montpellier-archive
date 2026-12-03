# How the run worked: Q156x8_18_156-8_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_18_156-8_094

Page: cote 156-8, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 12:52:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:45:29 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=31
2026-12-03 12:46:25 UTC  CROP  P01 P01_c01.jpg scan_box=587,165,796,239 size=700x248
2026-12-03 12:46:25 UTC  CROP  P02 P02_c01.jpg scan_box=1187,150,1284,239 size=700x642
2026-12-03 12:46:25 UTC  CROP  P03 P03_c01.jpg scan_box=340,363,827,441 size=700x112
2026-12-03 12:46:25 UTC  CROP  P11 P11_c01.jpg scan_box=253,983,456,1069 size=700x297
2026-12-03 12:46:25 UTC  CROP  P14 P14_c01.jpg scan_box=493,1078,722,1161 size=700x254
2026-12-03 12:46:25 UTC  CROP  P15 P15_c01.jpg scan_box=871,1066,1091,1137 size=700x226
2026-12-03 12:46:25 UTC  CROP  P17 P17_c01.jpg scan_box=249,1159,436,1243 size=700x314
2026-12-03 12:46:26 UTC  CROP  P20 P20_c01.jpg scan_box=245,1217,393,1302 size=700x402 on=G04
2026-12-03 12:46:26 UTC  CROP  P21 P21_c01.jpg scan_box=1081,1277,1301,1354 size=700x245
2026-12-03 12:46:26 UTC  CROP  P24 P24_c01.jpg scan_box=1187,1421,1347,1493 size=700x315
2026-12-03 12:46:26 UTC  CROP  P24 P24_c02.jpg scan_box=351,1561,1254,1669 size=700x84
2026-12-03 12:46:26 UTC  CROP  P24 P24_c03.jpg scan_box=369,1743,742,1824 size=700x152
2026-12-03 12:46:26 UTC  CROP  P25 P25_c01.jpg scan_box=263,1862,402,1938 size=700x383
2026-12-03 12:46:27 UTC  CROP  P26 P26_c01.jpg scan_box=422,1854,888,1935 size=700x122
2026-12-03 12:46:27 UTC  CROP  P27 P27_c01.jpg scan_box=1046,1861,1224,1920 size=700x232
2026-12-03 12:46:27 UTC  CROP  P28 P28_c01.jpg scan_box=269,1978,507,2059 size=700x238
2026-12-03 12:46:27 UTC  CROP  P29 P29_c01.jpg scan_box=922,1942,1132,2019 size=700x257
2026-12-03 12:46:27 UTC  CROP  P30 P30_c01.jpg scan_box=902,2016,1191,2092 size=700x184
2026-12-03 12:46:27 UTC  CROP  P31 P31_c01.jpg scan_box=1189,1992,1443,2080 size=700x243
2026-12-03 12:47:43 UTC  READINGS  places=17 letters=32 seen_sha256=77247bfccc8d5094747dbf404adea7cfb45a0d9d0f359f2ff3259b224959b6a2
2026-12-03 12:49:08 UTC  CROP  P24 P24_c04.jpg scan_box=441,1595,635,1670 size=700x271
2026-12-03 12:50:32 UTC  APPLY  places=17 changed=6 page_sha256=8e19691ecdef755b75cefca0d8e547fc64c39382ebb12647f44922e24cd1bccb answers_sha256=cd70cd90a4e104f09c3055b9f01602363e5eb27fa74f245dbeed839e22a095a2 unknown_commands=0
2026-12-03 12:50:32 UTC  DONE  all conditions hold
2026-12-03 12:52:16 UTC  DONE  all conditions hold
```
