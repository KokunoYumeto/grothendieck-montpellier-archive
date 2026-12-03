# How the run worked: Q47_01_47_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_01_47_004

Page: cote 47, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:30 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-03 11:52:32 UTC  CROP  P01 P01_c01.jpg scan_box=18,73,171,145 size=700x329
2026-12-03 11:52:33 UTC  CROP  P01 P01_c02.jpg scan_box=370,204,537,292 size=700x369
2026-12-03 11:52:33 UTC  CROP  P02 P02_c01.jpg scan_box=159,391,448,474 size=700x201 on=G02
2026-12-03 11:52:34 UTC  CROP  P02 P02_c02.jpg scan_box=99,474,508,601 size=700x217 on=G02
2026-12-03 11:52:34 UTC  CROP  P03 P03_c01.jpg scan_box=946,14,1370,140 size=700x208
2026-12-03 11:52:35 UTC  CROP  P03 P03_c02.jpg scan_box=1439,20,1665,151 size=700x406
2026-12-03 11:52:35 UTC  CROP  P03 P03_c03.jpg scan_box=1105,212,1434,281 size=700x147
2026-12-03 11:52:35 UTC  CROP  P04 P04_c01.jpg scan_box=990,410,1294,485 size=700x173
2026-12-03 11:52:36 UTC  CROP  P05 P05_c01.jpg scan_box=1098,487,1494,576 size=700x157
2026-12-03 11:52:36 UTC  CROP  P06 P06_c01.jpg scan_box=306,626,836,704 size=700x103
2026-12-03 11:52:37 UTC  CROP  P09 P09_c01.jpg scan_box=866,743,1511,856 size=700x123
2026-12-03 11:52:37 UTC  CROP  P12 P12_c01.jpg scan_box=841,864,1420,992 size=700x155
2026-12-03 11:52:38 UTC  CROP  P13 P13_c01.jpg scan_box=188,1013,355,1079 size=700x277
2026-12-03 11:53:15 UTC  CROP  P14 P14_c01.jpg scan_box=564,1091,961,1192 size=700x178
2026-12-03 11:53:15 UTC  CROP  P14 P14_c02.jpg scan_box=661,1199,1201,1266 size=700x87
2026-12-03 11:53:16 UTC  CROP  P14 P14_c03.jpg scan_box=745,1276,994,1361 size=700x239
2026-12-03 11:53:16 UTC  CROP  P15 P15_c01.jpg scan_box=226,1613,457,1718 size=700x318 on=G05
2026-12-03 11:53:16 UTC  CROP  P16 P16_c01.jpg scan_box=661,1579,802,1685 size=700x526
2026-12-03 11:53:17 UTC  CROP  P17 P17_c01.jpg scan_box=1252,1503,1610,1665 size=700x317
2026-12-03 11:53:17 UTC  CROP  P19 P19_c01.jpg scan_box=807,1726,1306,1828 size=700x143
2026-12-03 11:53:18 UTC  CROP  P20 P20_c01.jpg scan_box=390,1868,607,1982 size=700x368
2026-12-03 11:53:18 UTC  CROP  P20 P20_c02.jpg scan_box=596,1841,975,1971 size=700x240
2026-12-03 11:53:18 UTC  CROP  P21 P21_c01.jpg scan_box=234,1959,931,2066 size=700x107
2026-12-03 11:53:19 UTC  CROP  P22 P22_c01.jpg scan_box=632,1970,906,2035 size=700x166
2026-12-03 11:53:19 UTC  CROP  P24 P24_c01.jpg scan_box=1393,1815,1586,1975 size=700x580
2026-12-03 11:54:39 UTC  READINGS  places=18 letters=36 seen_sha256=90072151245fb6044fcffcfa8d471b1b77428e3deec7a166fad2ec3851b9b4c3
2026-12-03 11:55:41 UTC  CROP  P12 P12_c02.jpg scan_box=841,871,1011,954 size=700x342
2026-12-03 11:55:41 UTC  CROP  P14 P14_c04.jpg scan_box=660,1213,776,1281 size=700x410
2026-12-03 11:55:41 UTC  CROP  X01 X01_c01.jpg scan_box=1147,1737,1316,1806 size=700x286 on=G05
2026-12-03 11:59:21 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 11:59:50 UTC  APPLY  places=18 changed=14 page_sha256=95dc2f5212cdc81469462adf22f272b3bc53fa96564025dcfa44cc7368856230 answers_sha256=05b0decf137b4f8111e32faf2c1ff9d60e500f45d617ad2b7763c1206dee5dbd unknown_commands=0
2026-12-03 11:59:50 UTC  DONE  all conditions hold
```
