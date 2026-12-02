# How the run worked: Q8_82_8_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_82_8_029

Page: cote 8, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:46 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=25
2026-12-02 09:19:25 UTC  CROP  P01 P01_c01.jpg scan_box=128,63,568,168 size=700x167
2026-12-02 09:19:25 UTC  CROP  P02 P02_c01.jpg scan_box=598,22,809,143 size=700x401
2026-12-02 09:19:26 UTC  CROP  P03 P03_c01.jpg scan_box=886,30,1298,111 size=700x138
2026-12-02 09:19:26 UTC  CROP  P04 P04_c01.jpg scan_box=659,152,1028,258 size=700x201
2026-12-02 09:19:26 UTC  CROP  P05 P05_c01.jpg scan_box=222,291,504,375 size=700x209
2026-12-02 09:19:26 UTC  CROP  P06 P06_c01.jpg scan_box=177,413,322,570 size=646x700
2026-12-02 09:19:26 UTC  CROP  P07 P07_c01.jpg scan_box=267,433,380,505 size=700x446
2026-12-02 09:19:26 UTC  CROP  P08 P08_c01.jpg scan_box=446,417,601,614 size=551x700
2026-12-02 09:19:26 UTC  CROP  P09 P09_c01.jpg scan_box=644,410,871,500 size=700x278
2026-12-02 09:19:27 UTC  CROP  P10 P10_c01.jpg scan_box=932,408,1205,657 size=700x638
2026-12-02 09:19:27 UTC  CROP  P12 P12_c01.jpg scan_box=211,746,539,833 size=700x186 on=G02
2026-12-02 09:19:27 UTC  CROP  P13 P13_c01.jpg scan_box=224,849,566,1028 size=700x366
2026-12-02 09:19:27 UTC  CROP  P14 P14_c01.jpg scan_box=855,889,1335,990 size=700x147
2026-12-02 09:19:27 UTC  CROP  P16 P16_c01.jpg scan_box=778,1000,1361,1108 size=700x130 on=G03
2026-12-02 09:19:27 UTC  CROP  P17 P17_c01.jpg scan_box=675,1112,928,1203 size=700x252
2026-12-02 09:19:27 UTC  CROP  P17 P17_c02.jpg scan_box=1146,1114,1398,1270 size=700x433
2026-12-02 09:19:28 UTC  CROP  P18 P18_c01.jpg scan_box=265,1277,368,1361 size=700x571 on=page
2026-12-02 09:19:28 UTC  CROP  P21 P21_c01.jpg scan_box=667,1406,1157,1502 size=700x137 on=G04
2026-12-02 09:19:28 UTC  CROP  P22 P22_c01.jpg scan_box=688,1549,931,1622 size=700x210
2026-12-02 09:19:28 UTC  CROP  P23 P23_c01.jpg scan_box=781,1793,917,1889 size=700x494
2026-12-02 09:19:28 UTC  CROP  P24 P24_c01.jpg scan_box=907,1794,1257,1902 size=700x216
2026-12-02 09:20:27 UTC  CROP  P04 P04_c02.jpg scan_box=152,162,685,249 size=700x114
2026-12-02 09:20:27 UTC  CROP  P04 P04_c03.jpg scan_box=993,153,1507,286 size=700x181
2026-12-02 09:20:27 UTC  CROP  P09 P09_c02.jpg scan_box=615,548,727,613 size=700x406
2026-12-02 09:20:27 UTC  CROP  P10 P10_c02.jpg scan_box=1000,674,1344,825 size=700x307
2026-12-02 09:21:31 UTC  READINGS  places=20 letters=39 seen_sha256=af10340e0ffe9d629b9d05d43a56aafcf630dac6fc2dbeda53d0fea19a3c3ff1
2026-12-02 09:23:21 UTC  CROP  P12 P12_c02.jpg scan_box=1249,718,1344,809 size=700x671 on=G02
2026-12-02 09:23:21 UTC  CROP  P25 P25_c01.jpg scan_box=1030,1925,1159,2021 size=700x521
2026-12-02 09:23:22 UTC  CROP  P16 P16_c02.jpg scan_box=1116,997,1337,1093 size=700x304 on=G03
2026-12-02 09:24:50 UTC  CROP  X01 X01_c01.jpg scan_box=1533,1379,1645,1481 size=700x638 on=G04
2026-12-02 09:27:49 UTC  APPLY  places=20 changed=11 page_sha256=d9a4bb2d03be5d07fe34e435fc03fba69ee1d8ae799cd8ce9613b02aa2d94764 answers_sha256=f977eb3f328aa12190750da71c64709030b8bd8e71390c409283104c4647d70e unknown_commands=0
2026-12-02 09:27:49 UTC  DONE  all conditions hold
2026-12-02 09:51:52 UTC  DONE  all conditions hold
```
