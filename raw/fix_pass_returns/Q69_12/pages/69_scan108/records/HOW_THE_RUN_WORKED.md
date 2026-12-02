# How the run worked: Q69_12_69_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_12_69_108

Page: cote 69, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:52 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=21
2026-12-02 12:22:59 UTC  CROP  P02 P02_c01.jpg scan_box=1244,151,1382,234 size=700x421
2026-12-02 12:23:00 UTC  CROP  P04 P04_c01.jpg scan_box=1065,308,1250,398 size=700x341
2026-12-02 12:23:01 UTC  CROP  P04 P04_c02.jpg scan_box=1241,311,1432,415 size=700x381
2026-12-02 12:23:01 UTC  CROP  P06 P06_c01.jpg scan_box=210,619,359,707 size=700x413
2026-12-02 12:23:02 UTC  CROP  P07 P07_c01.jpg scan_box=794,598,966,729 size=700x533
2026-12-02 12:23:03 UTC  CROP  P08 P08_c01.jpg scan_box=1011,611,1156,727 size=700x560
2026-12-02 12:23:04 UTC  CROP  P09 P09_c01.jpg scan_box=1012,693,1196,767 size=700x282
2026-12-02 12:23:04 UTC  CROP  P12 P12_c01.jpg scan_box=414,935,625,1027 size=700x305
2026-12-02 12:23:05 UTC  CROP  P12 P12_c02.jpg scan_box=663,937,919,1033 size=700x262
2026-12-02 12:23:05 UTC  CROP  P13 P13_c01.jpg scan_box=217,1023,631,1103 size=700x135
2026-12-02 12:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=478,1099,802,1185 size=700x186
2026-12-02 12:23:06 UTC  CROP  P16 P16_c01.jpg scan_box=355,1164,581,1234 size=700x217
2026-12-02 12:23:07 UTC  CROP  P18 P18_c01.jpg scan_box=515,1300,703,1435 size=700x503
2026-12-02 12:23:07 UTC  CROP  P18 P18_c02.jpg scan_box=869,1325,1040,1431 size=700x434
2026-12-02 12:23:08 UTC  CROP  P19 P19_c01.jpg scan_box=518,1524,665,1605 size=700x386
2026-12-02 12:23:08 UTC  CROP  P20 P20_c01.jpg scan_box=516,1612,663,1697 size=700x405
2026-12-02 12:23:09 UTC  CROP  P21 P21_c01.jpg scan_box=1199,1621,1413,1701 size=700x262
2026-12-02 12:24:14 UTC  READINGS  places=14 letters=28 seen_sha256=70b9501bc1856b73bb894a35fa5e8b522263e384f3508664dd4e08659d545768
2026-12-02 12:24:28 UTC  CROP  X01 X01_c01.jpg scan_box=326,297,1022,396 size=700x100 on=G01
2026-12-02 12:24:29 UTC  CROP  X02 X02_c01.jpg scan_box=374,1606,447,1665 size=700x566 on=G04
2026-12-02 12:25:42 UTC  CROP  P18 P18_c03.jpg scan_box=584,1369,687,1413 size=700x299
2026-12-02 12:25:42 UTC  CROP  P04 P04_c03.jpg scan_box=1304,360,1426,408 size=700x275
2026-12-02 12:27:15 UTC  APPLY  places=14 changed=13 page_sha256=55cfefce9663875fcbc759cec1237866cea6eb49d3df4711fa4f9a73aecd05a4 answers_sha256=e8a2b23f45adb30fad5411f04bb14f8492148eb3603a0fd3b67f6bdbb029e352 unknown_commands=0
2026-12-02 12:27:16 UTC  DONE  all conditions hold
2026-12-02 12:59:56 UTC  APPLY  places=14 changed=14 page_sha256=499b03b3a490a2629bb22f87beadf3a2c5512d6df2c40dd78da4cc6bf6f68a1c answers_sha256=ac0135bab358f4e2b6a45a0a201d22726ee4c34a8a60a70c84d9df10c7d611c6 unknown_commands=0
2026-12-02 12:59:56 UTC  DONE  all conditions hold
2026-12-02 13:07:05 UTC  DONE  all conditions hold
```
