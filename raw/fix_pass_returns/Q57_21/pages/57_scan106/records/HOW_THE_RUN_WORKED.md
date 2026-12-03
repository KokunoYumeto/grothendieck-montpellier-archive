# How the run worked: Q57_21_57_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_21_57_106

Page: cote 57, scan 106. Written by tools/done.py from out/progress.log, 2026-12-03 15:13:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:28 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=22
2026-12-03 15:10:29 UTC  CROP  P03 P03_c01.jpg scan_box=485,205,697,290 size=700x281
2026-12-03 15:10:29 UTC  CROP  P04 P04_c01.jpg scan_box=1177,216,1306,297 size=700x440
2026-12-03 15:10:29 UTC  CROP  P05 P05_c01.jpg scan_box=283,290,499,404 size=700x369
2026-12-03 15:10:29 UTC  CROP  P08 P08_c01.jpg scan_box=697,836,1197,927 size=700x127
2026-12-03 15:10:29 UTC  CROP  P09 P09_c01.jpg scan_box=1364,800,1543,910 size=700x430
2026-12-03 15:10:30 UTC  CROP  P10 P10_c01.jpg scan_box=802,923,918,1037 size=700x688
2026-12-03 15:10:30 UTC  CROP  P11 P11_c01.jpg scan_box=1177,941,1617,1032 size=700x145
2026-12-03 15:10:30 UTC  CROP  P12 P12_c01.jpg scan_box=1043,1040,1187,1161 size=700x588
2026-12-03 15:10:30 UTC  CROP  P13 P13_c01.jpg scan_box=369,1300,729,1410 size=700x214
2026-12-03 15:10:30 UTC  CROP  P14 P14_c01.jpg scan_box=1035,1312,1192,1399 size=700x388
2026-12-03 15:10:31 UTC  CROP  P18 P18_c01.jpg scan_box=674,1774,1035,1871 size=700x188
2026-12-03 15:10:31 UTC  CROP  P22 P22_c01.jpg scan_box=1466,2019,1606,2125 size=700x530
2026-12-03 15:10:31 UTC  CROP  P01 P01_c01.jpg scan_box=242,98,979,203 size=700x100
2026-12-03 15:11:23 UTC  READINGS  places=13 letters=25 seen_sha256=55056a4e2c5eb3ed5414e9ea677609a24fbb100047eaa02774efe485b549e0d6
2026-12-03 15:12:40 UTC  CROP  P22 P22_c02.jpg scan_box=1605,2010,1682,2110 size=539x700 on=page.jpg
2026-12-03 15:12:53 UTC  CROP  P22 P22_c03.jpg scan_box=1552,2048,1667,2140 size=700x560 on=page.jpg
2026-12-03 15:13:54 UTC  APPLY  places=13 changed=5 page_sha256=29dc9a086d041dd8c581b9ca9259d254ad4b584264ad59473bc44098c919eaad answers_sha256=4688326a3871c5c66f89306c2926559225c65cc20906c667bf67a8f085acb729 unknown_commands=0
2026-12-03 15:13:54 UTC  DONE  all conditions hold
```
