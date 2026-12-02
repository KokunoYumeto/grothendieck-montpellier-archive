# How the run worked: Q14_10_14_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_10_14_031

Page: cote 14, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 10:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:55:12 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-02 09:57:05 UTC  CROP  P01 P01_c01.jpg scan_box=1111,80,1642,199 size=700x157
2026-12-02 09:57:06 UTC  CROP  P05 P05_c01.jpg scan_box=345,350,792,455 size=700x164
2026-12-02 09:57:06 UTC  CROP  P06 P06_c01.jpg scan_box=1149,329,1535,417 size=700x160
2026-12-02 09:57:06 UTC  CROP  P07 P07_c01.jpg scan_box=193,449,518,550 size=700x218
2026-12-02 09:57:06 UTC  CROP  P08 P08_c01.jpg scan_box=638,408,818,539 size=700x509
2026-12-02 09:57:06 UTC  CROP  P10 P10_c01.jpg scan_box=819,525,1291,637 size=700x166
2026-12-02 09:57:06 UTC  CROP  P11 P11_c01.jpg scan_box=1287,613,1673,750 size=700x248
2026-12-02 09:57:06 UTC  CROP  P12 P12_c01.jpg scan_box=487,872,819,1028 size=700x329
2026-12-02 09:57:07 UTC  CROP  P12 P12_c02.jpg scan_box=822,875,1186,973 size=700x188
2026-12-02 09:57:07 UTC  CROP  P13 P13_c01.jpg scan_box=907,989,1222,1065 size=700x169
2026-12-02 09:57:07 UTC  CROP  P14 P14_c01.jpg scan_box=564,1120,1145,1252 size=700x159
2026-12-02 09:57:07 UTC  CROP  P15 P15_c01.jpg scan_box=535,1252,628,1339 size=700x655
2026-12-02 09:57:07 UTC  CROP  P15 P15_c02.jpg scan_box=1109,1206,1583,1299 size=700x137
2026-12-02 09:57:07 UTC  CROP  P16 P16_c01.jpg scan_box=1141,1349,1257,1411 size=700x374
2026-12-02 09:57:07 UTC  CROP  P17 P17_c01.jpg scan_box=1422,1308,1538,1381 size=700x441
2026-12-02 09:57:08 UTC  CROP  P18 P18_c01.jpg scan_box=776,1431,972,1528 size=700x346
2026-12-02 09:57:08 UTC  CROP  P21 P21_c01.jpg scan_box=573,1868,945,2095 size=700x427
2026-12-02 09:57:08 UTC  CROP  P22 P22_c01.jpg scan_box=1007,1909,1313,2025 size=700x265
2026-12-02 09:57:08 UTC  CROP  P23 P23_c01.jpg scan_box=1413,1985,1667,2071 size=700x237
2026-12-02 09:57:08 UTC  CROP  P24 P24_c01.jpg scan_box=1360,1768,1674,1975 size=700x461 on=page.jpg
2026-12-02 09:58:52 UTC  CROP  P14 P14_c02.jpg scan_box=947,1125,1042,1205 size=700x589
2026-12-02 09:59:45 UTC  READINGS  places=19 letters=38 seen_sha256=ee70a614098e84fa11296ac7507a3a574aad02db75e00ca4dad35e22edfec7e0
2026-12-02 10:01:49 UTC  CROP  X01 X01_c01.jpg scan_box=541,1256,627,1337 size=700x659 on=G03
2026-12-02 10:01:49 UTC  CROP  X02 X02_c01.jpg scan_box=1197,1210,1287,1293 size=700x646 on=G03
2026-12-02 10:03:16 UTC  APPLY  places=19 changed=8 page_sha256=96b774e437908ae2b0b1aa4b391d7c5923c48be6ed0f22614442ca4c439cfc24 answers_sha256=f3a2c0c0d6060ebb41e97bc6902be740fced40e02c99f721abc1d81f90d561c5 unknown_commands=0
2026-12-02 10:03:16 UTC  DONE  all conditions hold
2026-12-02 10:13:56 UTC  APPLY  places=19 changed=8 page_sha256=96b774e437908ae2b0b1aa4b391d7c5923c48be6ed0f22614442ca4c439cfc24 answers_sha256=f5f527ccebb830c27c47bf5309992e4fe93ae21e4a6b8617855f7258bacdc361 unknown_commands=0
2026-12-02 10:13:56 UTC  DONE  all conditions hold
2026-12-02 10:15:23 UTC  DONE  all conditions hold
```
