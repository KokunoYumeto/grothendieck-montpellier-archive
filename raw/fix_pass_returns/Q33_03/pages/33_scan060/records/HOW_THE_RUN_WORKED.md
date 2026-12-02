# How the run worked: Q33_03_33_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_03_33_060

Page: cote 33, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:46 UTC  PLACES  places=14 pictures=2 his=0 placed_by_map=14
2026-12-02 11:46:14 UTC  CROP  P01 P01_c01.jpg scan_box=338,15,710,81 size=700x124
2026-12-02 11:46:14 UTC  CROP  P01 P01_c02.jpg scan_box=702,15,1359,86 size=700x76
2026-12-02 11:46:15 UTC  CROP  P02 P02_c01.jpg scan_box=1061,83,1278,178 size=700x306
2026-12-02 11:46:15 UTC  CROP  P03 P03_c01.jpg scan_box=1519,94,1645,157 size=700x350
2026-12-02 11:46:15 UTC  CROP  P04 P04_c01.jpg scan_box=399,152,556,220 size=700x303
2026-12-02 11:46:15 UTC  CROP  P05 P05_c01.jpg scan_box=588,178,853,258 size=700x211
2026-12-02 11:46:15 UTC  CROP  P06 P06_c01.jpg scan_box=1097,152,1194,220 size=700x491
2026-12-02 11:46:15 UTC  CROP  P07 P07_c01.jpg scan_box=484,275,1083,363 size=700x103
2026-12-02 11:46:16 UTC  CROP  P08 P08_c01.jpg scan_box=824,335,1009,402 size=700x254
2026-12-02 11:46:16 UTC  CROP  P09 P09_c01.jpg scan_box=1505,313,1619,393 size=700x491
2026-12-02 11:46:16 UTC  CROP  P10 P10_c01.jpg scan_box=1183,389,1578,498 size=700x193
2026-12-02 11:46:16 UTC  CROP  P11 P11_c01.jpg scan_box=890,575,1202,669 size=700x211
2026-12-02 11:46:16 UTC  CROP  P11 P11_c02.jpg scan_box=1165,528,1336,657 size=700x528
2026-12-02 11:46:17 UTC  CROP  P12 P12_c01.jpg scan_box=263,692,614,812 size=700x239
2026-12-02 11:46:17 UTC  CROP  P13 P13_c01.jpg scan_box=667,666,790,777 size=700x632
2026-12-02 11:46:17 UTC  CROP  P14 P14_c01.jpg scan_box=1044,660,1629,840 size=700x215
2026-12-02 11:48:15 UTC  READINGS  places=14 letters=28 seen_sha256=5d46b747cd46f8ca7c0ebe65b8c30dee4fa25e60d853296fc6c0c2ee050d20c7
2026-12-02 11:51:02 UTC  CROP  X01 X01_c01.jpg scan_box=550,278,908,407 size=700x252 on=G01
2026-12-02 11:51:02 UTC  CROP  X02 X02_c01.jpg scan_box=1459,306,1621,397 size=700x393 on=G01
2026-12-02 11:51:02 UTC  CROP  X03 X03_c01.jpg scan_box=884,70,1013,147 size=700x418 on=G01
2026-12-02 11:51:02 UTC  CROP  X04 X04_c01.jpg scan_box=1292,555,1480,637 size=700x305 on=G02
2026-12-02 11:54:04 UTC  APPLY  places=14 changed=10 page_sha256=7f9de40004e64d9bc52f14f1d6515b0c8298667e5f7ba5779730d04a0180c528 answers_sha256=373c72ddb198294d13fa7e18ffdf23c0de460c17f4cd950f6dd8db9163bc97e1 unknown_commands=0
2026-12-02 11:54:04 UTC  DONE  all conditions hold
2026-12-02 12:04:05 UTC  APPLY  places=14 changed=10 page_sha256=5d5d14a979ba049309b3427dbd6224dffba166570bf6aa821db1faa33ecbc902 answers_sha256=7d74f97870b0755092b46343fc2eaa1a0471be869bbf63ee8320b6be64cc59f7 unknown_commands=0
2026-12-02 12:04:05 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
