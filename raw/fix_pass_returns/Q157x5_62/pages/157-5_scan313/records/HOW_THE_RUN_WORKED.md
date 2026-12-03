# How the run worked: Q157x5_62_157-5_313

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_62_157-5_313

Page: cote 157-5, scan 313. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:26 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=31
2026-12-03 15:36:10 UTC  CROP  P01 P01_c01.jpg scan_box=771,14,871,72 size=700x406
2026-12-03 15:36:10 UTC  CROP  P02 P02_c01.jpg scan_box=580,41,667,158 size=521x700
2026-12-03 15:36:11 UTC  CROP  P02 P02_c02.jpg scan_box=611,218,714,315 size=700x659
2026-12-03 15:36:11 UTC  CROP  P03 P03_c01.jpg scan_box=985,85,1291,185 size=700x229
2026-12-03 15:36:11 UTC  CROP  P06 P06_c01.jpg scan_box=268,389,583,625 size=700x524
2026-12-03 15:36:12 UTC  CROP  P06 P06_c02.jpg scan_box=633,380,1034,625 size=700x428
2026-12-03 15:36:12 UTC  CROP  P07 P07_c01.jpg scan_box=396,652,473,739 size=620x700
2026-12-03 15:36:12 UTC  CROP  P12 P12_c01.jpg scan_box=1121,981,1246,1085 size=700x582
2026-12-03 15:36:13 UTC  CROP  P16 P16_c01.jpg scan_box=615,1224,714,1306 size=700x580
2026-12-03 15:36:13 UTC  CROP  P18 P18_c01.jpg scan_box=504,1370,705,1477 size=700x373
2026-12-03 15:36:13 UTC  CROP  P19 P19_c01.jpg scan_box=1050,1334,1314,1416 size=700x217
2026-12-03 15:36:14 UTC  CROP  P21 P21_c01.jpg scan_box=1373,1412,1465,1499 size=700x662
2026-12-03 15:36:14 UTC  CROP  P24 P24_c01.jpg scan_box=261,1806,534,1887 size=700x208
2026-12-03 15:36:14 UTC  CROP  P26 P26_c01.jpg scan_box=1185,1916,1307,1994 size=700x448
2026-12-03 15:36:14 UTC  CROP  P27 P27_c01.jpg scan_box=270,2046,445,2147 size=700x404
2026-12-03 15:36:15 UTC  CROP  P28 P28_c01.jpg scan_box=699,2035,788,2100 size=700x511
2026-12-03 15:36:15 UTC  CROP  X01 X01_c01.jpg scan_box=867,212,1156,293 size=700x196 on=G01
2026-12-03 15:36:15 UTC  CROP  X02 X02_c01.jpg scan_box=416,1094,617,1203 size=700x380 on=G03
2026-12-03 15:36:16 UTC  CROP  X03 X03_c01.jpg scan_box=925,1545,1129,1646 size=700x347 on=G04
2026-12-03 15:38:45 UTC  READINGS  places=14 letters=14 seen_sha256=a20ba58925eac127c793b63fe9354981cb46ded43b79d2c96609e45e42b10589
2026-12-03 15:42:34 UTC  APPLY  places=14 changed=11 page_sha256=9230c7a9d70d147c4c9f47242f1f9c27effd081b3e86e3b2733149f2de72f201 answers_sha256=d1496a2b38550682ef97dfec7c8b7bab079c0cc4ea167df2acaf5e008e3a2410 unknown_commands=0
2026-12-03 15:42:34 UTC  DONE  all conditions hold
2026-12-03 15:57:38 UTC  DONE  all conditions hold
```
