# How the run worked: Q161x6_01_161-6_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_01_161-6_005

Page: cote 161-6, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:55 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=32
2026-12-02 09:12:53 UTC  CROP  P01 P01_c01.jpg scan_box=478,250,635,307 size=700x254
2026-12-02 09:12:53 UTC  CROP  P02 P02_c01.jpg scan_box=625,314,783,388 size=700x328
2026-12-02 09:12:54 UTC  CROP  P02 P02_c02.jpg scan_box=987,311,1070,377 size=700x557
2026-12-02 09:12:54 UTC  CROP  P03 P03_c01.jpg scan_box=736,397,931,443 size=700x165
2026-12-02 09:12:54 UTC  CROP  P04 P04_c01.jpg scan_box=936,440,1134,504 size=700x226
2026-12-02 09:12:54 UTC  CROP  P04 P04_c02.jpg scan_box=1267,435,1441,517 size=700x330
2026-12-02 09:12:54 UTC  CROP  P05 P05_c01.jpg scan_box=608,613,1037,680 size=700x109
2026-12-02 09:12:54 UTC  CROP  P05 P05_c02.jpg scan_box=1035,609,1489,681 size=700x111
2026-12-02 09:12:55 UTC  CROP  P06 P06_c01.jpg scan_box=1251,706,1630,780 size=700x137
2026-12-02 09:12:55 UTC  CROP  P10 P10_c01.jpg scan_box=733,993,891,1073 size=700x354
2026-12-02 09:12:55 UTC  CROP  P11 P11_c01.jpg scan_box=569,1136,1057,1198 size=700x89
2026-12-02 09:12:55 UTC  CROP  P14 P14_c01.jpg scan_box=603,1273,1091,1333 size=700x86
2026-12-02 09:12:55 UTC  CROP  P15 P15_c01.jpg scan_box=1227,1321,1696,1420 size=700x148
2026-12-02 09:12:55 UTC  CROP  P19 P19_c01.jpg scan_box=397,1679,590,1752 size=700x265
2026-12-02 09:12:55 UTC  CROP  P21 P21_c01.jpg scan_box=662,1812,884,1885 size=700x230
2026-12-02 09:12:56 UTC  CROP  P28 P28_c01.jpg scan_box=19,2067,452,2148 size=700x131
2026-12-02 09:12:56 UTC  CROP  P28 P28_c02.jpg scan_box=435,2063,988,2123 size=700x76
2026-12-02 09:12:56 UTC  CROP  P30 P30_c01.jpg scan_box=1173,2102,1409,2147 size=700x133
2026-12-02 09:12:56 UTC  CROP  P32 P32_c01.jpg scan_box=627,2148,865,2196 size=700x141
2026-12-02 09:12:56 UTC  CROP  P33 P33_c01.jpg scan_box=1158,272,1616,376 size=700x159 on=G01
2026-12-02 09:12:56 UTC  CROP  P33 P33_c02.jpg scan_box=1304,360,1710,431 size=700x122 on=G01
2026-12-02 09:12:56 UTC  CROP  P34 P34_c01.jpg scan_box=24,456,216,693 size=567x700 on=G01
2026-12-02 09:12:57 UTC  CROP  P35 P35_c01.jpg scan_box=19,1327,328,1448 size=700x274 on=G03
2026-12-02 09:12:57 UTC  CROP  P35 P35_c02.jpg scan_box=21,1457,300,1646 size=700x474 on=G04
2026-12-02 09:13:37 UTC  CROP  X01 X01_c01.jpg scan_box=667,249,834,331 size=700x344 on=G01
2026-12-02 09:13:37 UTC  CROP  P18 P18_c01.jpg scan_box=1180,1524,1689,1615 size=700x125
2026-12-02 09:13:37 UTC  CROP  P35 P35_c03.jpg scan_box=569,1399,967,1461 size=700x109 on=G04
2026-12-02 09:14:31 UTC  READINGS  places=18 letters=36 seen_sha256=61668dec12eceda12f11e155c91f9540986bd6d95b338e00b103ed5dbae58011
2026-12-02 09:15:43 UTC  CROP  P28 P28_c03.jpg scan_box=635,1888,841,1941 size=700x180 on=G06
2026-12-02 09:16:23 UTC  CROP  X02 X02_c01.jpg scan_box=242,2087,432,2166 size=700x291 on=G06
2026-12-02 09:17:43 UTC  APPLY  places=18 changed=9 page_sha256=43ac6e03af22dc1acf44dc14546a0dc9856ecfb264a671da617f1e2f7f75578b answers_sha256=db5d0b160f15530d7006f0c706578b64afad5f19e77663795ecfbbecb4bb57df unknown_commands=0
2026-12-02 09:17:43 UTC  DONE  all conditions hold
2026-12-02 09:43:46 UTC  APPLY  places=18 changed=10 page_sha256=7479dee9ce09f2496aaf7d8f636897da29354da59cbf701d2afed668f243e65f answers_sha256=b34be19ad8a20e9c3bcae3863e2a3be2132b33bfa5ef61322140d1c17a8efb73 unknown_commands=0
2026-12-02 09:43:46 UTC  DONE  all conditions hold
2026-12-02 09:46:43 UTC  APPLY  places=18 changed=10 page_sha256=7479dee9ce09f2496aaf7d8f636897da29354da59cbf701d2afed668f243e65f answers_sha256=6efe7ceea82828cd4fd8b70f1c91d1e6196476105d36979e904c87596e794f9c unknown_commands=0
2026-12-02 09:46:43 UTC  DONE  all conditions hold
2026-12-02 09:48:00 UTC  DONE  all conditions hold
```
