# How the run worked: Q161x2_02_161-2_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_02_161-2_047

Page: cote 161-2, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 10:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 17 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:47:45 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=36
2026-12-02 09:49:00 UTC  CROP  P01 P01_c01.jpg scan_box=343,115,492,190 size=700x352
2026-12-02 09:49:00 UTC  CROP  P02 P02_c01.jpg scan_box=765,42,1297,160 size=700x155
2026-12-02 09:49:00 UTC  CROP  P03 P03_c01.jpg scan_box=721,169,840,258 size=700x524
2026-12-02 09:49:00 UTC  CROP  P04 P04_c01.jpg scan_box=845,212,919,268 size=700x530
2026-12-02 09:49:01 UTC  CROP  P05 P05_c01.jpg scan_box=993,214,1177,269 size=700x209
2026-12-02 09:49:01 UTC  CROP  P06 P06_c01.jpg scan_box=709,291,902,351 size=700x218
2026-12-02 09:49:01 UTC  CROP  P07 P07_c01.jpg scan_box=805,349,927,406 size=700x327
2026-12-02 09:49:01 UTC  CROP  P10 P10_c01.jpg scan_box=1005,389,1190,464 size=700x284
2026-12-02 09:49:01 UTC  CROP  P12 P12_c01.jpg scan_box=125,523,445,611 size=700x192
2026-12-02 09:49:01 UTC  CROP  P13 P13_c01.jpg scan_box=471,625,613,675 size=700x246
2026-12-02 09:49:02 UTC  CROP  P14 P14_c01.jpg scan_box=746,621,970,697 size=700x238
2026-12-02 09:49:02 UTC  CROP  P14 P14_c02.jpg scan_box=1015,594,1294,778 size=700x462
2026-12-02 09:49:02 UTC  CROP  P15 P15_c01.jpg scan_box=461,765,813,821 size=700x111
2026-12-02 09:49:02 UTC  CROP  P17 P17_c01.jpg scan_box=999,766,1175,818 size=700x207
2026-12-02 09:49:02 UTC  CROP  P19 P19_c01.jpg scan_box=454,806,558,866 size=700x404
2026-12-02 09:49:02 UTC  CROP  P20 P20_c01.jpg scan_box=604,807,766,885 size=700x337
2026-12-02 09:49:02 UTC  CROP  P21 P21_c01.jpg scan_box=689,858,782,898 size=700x301
2026-12-02 09:49:03 UTC  CROP  P22 P22_c01.jpg scan_box=909,849,973,911 size=700x678
2026-12-02 09:49:03 UTC  CROP  P23 P23_c01.jpg scan_box=474,903,665,976 size=700x268
2026-12-02 09:49:03 UTC  CROP  P25 P25_c01.jpg scan_box=433,981,566,1072 size=700x479
2026-12-02 09:49:03 UTC  CROP  P26 P26_c01.jpg scan_box=960,1007,1294,1108 size=700x212
2026-12-02 09:49:03 UTC  CROP  P26 P26_c02.jpg scan_box=816,1109,1044,1202 size=700x286
2026-12-02 09:49:03 UTC  CROP  P28 P28_c01.jpg scan_box=700,1210,946,1266 size=700x159
2026-12-02 09:49:03 UTC  CROP  P30 P30_c01.jpg scan_box=1148,1193,1228,1253 size=700x525
2026-12-02 09:49:04 UTC  CROP  P31 P31_c01.jpg scan_box=831,1253,973,1305 size=700x256
2026-12-02 09:49:04 UTC  CROP  P32 P32_c01.jpg scan_box=135,1321,655,1397 size=700x102
2026-12-02 09:49:04 UTC  CROP  P33 P33_c01.jpg scan_box=197,1358,1095,1438 size=700x62
2026-12-02 09:49:04 UTC  CROP  P34 P34_c01.jpg scan_box=178,1462,641,1525 size=700x95
2026-12-02 09:49:04 UTC  CROP  P35 P35_c01.jpg scan_box=755,1548,1065,1655 size=700x242
2026-12-02 09:49:04 UTC  CROP  P35 P35_c02.jpg scan_box=160,1585,628,1695 size=700x165
2026-12-02 09:49:04 UTC  CROP  P36 P36_c01.jpg scan_box=558,1672,743,1750 size=700x295
2026-12-02 09:49:05 UTC  CROP  P36 P36_c02.jpg scan_box=678,1671,1219,1753 size=700x106
2026-12-02 09:49:05 UTC  CROP  P37 P37_c01.jpg scan_box=69,174,375,406 size=700x531 on=G01
2026-12-02 09:50:35 UTC  CROP  P30 P30_c02.jpg scan_box=1214,1201,1319,1251 size=700x333 on=G03
2026-12-02 09:58:06 UTC  READINGS  places=29 letters=58 seen_sha256=dd38e37412f130fa06d50c6f2a6a65ced8ca22778f217fc780e1dbc4fc757af1
2026-12-02 10:27:23 UTC  APPLY  places=29 changed=15 page_sha256=45dac3ad88fd019cfd01e7ad8ab0c31bc0322e2f845cbad001515f40d611f803 answers_sha256=1071af69d5c4e2a63cf9fd1b2a4c26d96c19122543310215e35761fd052f58d2 unknown_commands=0
2026-12-02 10:27:24 UTC  DONE  all conditions hold
2026-12-02 10:28:15 UTC  APPLY  places=29 changed=15 page_sha256=40aa1db76d8abb3572235e2ccca2d302c98c3970bc1a0d5b48d38dce3518b342 answers_sha256=79ff8f97ccd230128d5d0d8b9ab0bd03d73ca65b51f31b05a776857581b9381f unknown_commands=0
2026-12-02 10:28:16 UTC  DONE  all conditions hold
2026-12-02 10:29:07 UTC  DONE  all conditions hold
```
