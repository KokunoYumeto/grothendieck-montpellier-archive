# How the run worked: Q157x4_49_157-4_244

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_49_157-4_244

Page: cote 157-4, scan 244. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:56 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=22
2026-12-03 15:11:52 UTC  CROP  P01 P01_c01.jpg scan_box=314,98,384,206 size=454x700
2026-12-03 15:11:53 UTC  CROP  P03 P03_c01.jpg scan_box=1344,176,1638,287 size=700x264
2026-12-03 15:11:53 UTC  CROP  P04 P04_c01.jpg scan_box=779,290,906,371 size=700x446
2026-12-03 15:11:53 UTC  CROP  P05 P05_c01.jpg scan_box=1398,301,1475,397 size=561x700
2026-12-03 15:11:53 UTC  CROP  P06 P06_c01.jpg scan_box=395,640,477,749 size=527x700
2026-12-03 15:11:54 UTC  CROP  P07 P07_c01.jpg scan_box=1494,518,1571,609 size=592x700
2026-12-03 15:11:54 UTC  CROP  P11 P11_c01.jpg scan_box=403,1016,459,1114 size=400x700
2026-12-03 15:11:54 UTC  CROP  P12 P12_c01.jpg scan_box=1440,1019,1666,1121 size=700x316
2026-12-03 15:11:54 UTC  CROP  P14 P14_c01.jpg scan_box=1295,1090,1640,1202 size=700x227
2026-12-03 15:11:55 UTC  CROP  P15 P15_c01.jpg scan_box=529,1343,726,1426 size=700x295
2026-12-03 15:11:55 UTC  CROP  P16 P16_c01.jpg scan_box=311,1570,524,1670 size=700x329
2026-12-03 15:11:55 UTC  CROP  P17 P17_c01.jpg scan_box=978,1871,1061,1954 size=700x700
2026-12-03 15:11:55 UTC  CROP  P18 P18_c01.jpg scan_box=872,1971,997,2063 size=700x515
2026-12-03 15:11:56 UTC  CROP  P19 P19_c01.jpg scan_box=1339,1917,1436,2019 size=666x700
2026-12-03 15:11:56 UTC  CROP  P20 P20_c01.jpg scan_box=902,1995,1321,2079 size=700x140
2026-12-03 15:11:56 UTC  CROP  P21 P21_c01.jpg scan_box=1339,2031,1484,2103 size=700x348
2026-12-03 15:11:56 UTC  CROP  P22 P22_c01.jpg scan_box=1204,2117,1300,2214 size=693x700
2026-12-03 15:14:14 UTC  READINGS  places=17 letters=17 seen_sha256=f743dce3a13f947d25d7943f4675b1bfc15517d94225de1a5a2fac2a9d35f272
2026-12-03 15:15:39 UTC  CROP  X01 X01_c01.jpg scan_box=358,234,783,338 size=700x171 on=G01
2026-12-03 15:15:39 UTC  CROP  X02 X02_c01.jpg scan_box=627,785,832,871 size=700x294 on=G02
2026-12-03 15:15:40 UTC  CROP  P18 P18_c02.jpg scan_box=995,2122,1068,2200 size=655x700
2026-12-03 15:17:16 UTC  APPLY  places=17 changed=13 page_sha256=2b5df90cbdd103e6ee4be0a1b7a0e5fa4befb847bbccc987ebe9210933adc97f answers_sha256=fe7e6742893f2d98a2c194cbef167a5d447eef90ae3410826ad7c5c7f3582e52 unknown_commands=0
2026-12-03 15:17:17 UTC  DONE  all conditions hold
```
