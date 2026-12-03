# How the run worked: Q29_15_29_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_15_29_094

Page: cote 29, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 9 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:45 UTC  PLACES  places=22 pictures=4 his=9 placed_by_map=27
2026-12-03 15:08:20 UTC  CROP  P01 P01_c01.jpg scan_box=379,138,1042,250 size=700x118
2026-12-03 15:08:21 UTC  CROP  P02 P02_c01.jpg scan_box=1147,200,1390,282 size=700x236
2026-12-03 15:08:21 UTC  CROP  P03 P03_c01.jpg scan_box=755,303,878,386 size=700x472
2026-12-03 15:08:21 UTC  CROP  P04 P04_c01.jpg scan_box=684,394,949,493 size=700x262
2026-12-03 15:08:21 UTC  CROP  P05 P05_c01.jpg scan_box=841,523,967,604 size=700x450
2026-12-03 15:08:21 UTC  CROP  P08 P08_c01.jpg scan_box=534,627,714,727 size=700x389
2026-12-03 15:08:21 UTC  CROP  P11 P11_c01.jpg scan_box=1236,728,1323,813 size=700x684
2026-12-03 15:08:22 UTC  CROP  P12 P12_c01.jpg scan_box=335,850,677,972 size=700x250
2026-12-03 15:08:22 UTC  CROP  P12 P12_c02.jpg scan_box=1281,841,1652,938 size=700x183
2026-12-03 15:08:22 UTC  CROP  P13 P13_c01.jpg scan_box=321,1012,495,1080 size=700x274
2026-12-03 15:08:22 UTC  CROP  P14 P14_c01.jpg scan_box=945,1038,1424,1108 size=700x102
2026-12-03 15:08:22 UTC  CROP  P14 P14_c02.jpg scan_box=1434,1017,1697,1183 size=700x442
2026-12-03 15:08:23 UTC  CROP  P15 P15_c01.jpg scan_box=1043,1087,1434,1199 size=700x201
2026-12-03 15:08:23 UTC  CROP  P16 P16_c01.jpg scan_box=603,1230,1150,1365 size=700x173
2026-12-03 15:08:58 UTC  CROP  P18 P18_c01.jpg scan_box=464,1558,729,1655 size=700x256
2026-12-03 15:08:58 UTC  CROP  P19 P19_c01.jpg scan_box=744,1646,856,1730 size=700x525
2026-12-03 15:08:58 UTC  CROP  P20 P20_c01.jpg scan_box=573,1723,920,1861 size=700x278
2026-12-03 15:08:58 UTC  CROP  P21 P21_c01.jpg scan_box=361,1861,573,1966 size=700x347
2026-12-03 15:08:59 UTC  CROP  P22 P22_c01.jpg scan_box=539,1926,875,2021 size=700x198
2026-12-03 15:08:59 UTC  CROP  P22 P22_c02.jpg scan_box=864,1909,1210,2022 size=700x229
2026-12-03 15:08:59 UTC  CROP  P24 P24_c01.jpg scan_box=372,2050,853,2159 size=700x159
2026-12-03 15:08:59 UTC  CROP  P25 P25_c01.jpg scan_box=1203,2042,1452,2123 size=700x228
2026-12-03 15:08:59 UTC  CROP  P27 P27_c01.jpg scan_box=1238,2086,1694,2166 size=700x123
2026-12-03 15:09:00 UTC  CROP  P28 P28_c01.jpg scan_box=54,1550,289,1789 size=688x700 on=G04
2026-12-03 15:09:00 UTC  CROP  P29 P29_c01.jpg scan_box=12,1926,216,2168 size=590x700 on=G04
2026-12-03 15:10:02 UTC  READINGS  places=22 letters=41 seen_sha256=08085a43af53191cc7d9dd47b992a8cb116337ee40127b06fddcc60e4aa6ec62
2026-12-03 15:11:13 UTC  CROP  P14 P14_c03.jpg scan_box=945,903,1684,988 size=700x81 on=G02
2026-12-03 15:11:13 UTC  CROP  P27 P27_c02.jpg scan_box=1440,2066,1707,2171 size=700x275 on=page.jpg
2026-12-03 15:14:42 UTC  CROP  X01 X01_c01.jpg scan_box=1091,1991,1326,2074 size=700x247 on=G04
2026-12-03 15:22:59 UTC  APPLY  places=22 changed=13 page_sha256=925713de53340d348f9d6c295c60322b1f08226ffad38c87bc4c65cc52ec23fd answers_sha256=9188b511fe2ec63e49bd4db069349d8a24142cebed4b08a0fb3cf91b9a363109 unknown_commands=1
2026-12-03 15:23:34 UTC  APPLY  places=22 changed=13 page_sha256=a6a6defe7c354a1597da8b59c6f681f665da1bbf3bef9635919201a863f2257b answers_sha256=5a58a4efda8007822cf9618f32095e25c52e153a7b974d899488d284566b46ac unknown_commands=0
2026-12-03 15:23:52 UTC  DONE  all conditions hold
2026-12-03 15:24:56 UTC  DONE  all conditions hold
```
