# How the run worked: Q21_02_21_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_02_21_016

Page: cote 21, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 18 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 4 |
| SKELETON | 12 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 27 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 23 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:40 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=40
2026-12-02 09:23:06 UTC  CROP  P01 P01_c01.jpg scan_box=423,130,527,191 size=700x411
2026-12-02 09:23:06 UTC  CROP  P03 P03_c01.jpg scan_box=733,145,848,210 size=700x396
2026-12-02 09:23:06 UTC  CROP  P04 P04_c01.jpg scan_box=223,249,441,320 size=700x228
2026-12-02 09:23:06 UTC  CROP  P05 P05_c01.jpg scan_box=246,307,473,386 size=700x244
2026-12-02 09:23:06 UTC  CROP  P06 P06_c01.jpg scan_box=490,312,605,367 size=700x335
2026-12-02 09:23:07 UTC  CROP  P07 P07_c01.jpg scan_box=715,322,870,388 size=700x298
2026-12-02 09:23:07 UTC  CROP  P08 P08_c01.jpg scan_box=427,412,658,507 size=700x288
2026-12-02 09:23:07 UTC  CROP  P09 P09_c01.jpg scan_box=454,490,594,564 size=700x370
2026-12-02 09:23:07 UTC  CROP  P12 P12_c01.jpg scan_box=257,572,586,665 size=700x198
2026-12-02 09:23:07 UTC  CROP  P13 P13_c01.jpg scan_box=831,595,1089,681 size=700x233
2026-12-02 09:23:07 UTC  CROP  P15 P15_c01.jpg scan_box=1078,817,1173,874 size=700x420
2026-12-02 09:23:08 UTC  CROP  P16 P16_c01.jpg scan_box=1212,810,1425,875 size=700x214
2026-12-02 09:23:08 UTC  CROP  P17 P17_c01.jpg scan_box=384,896,625,975 size=700x229
2026-12-02 09:23:08 UTC  CROP  P18 P18_c01.jpg scan_box=862,896,1104,976 size=700x231
2026-12-02 09:23:08 UTC  CROP  P19 P19_c01.jpg scan_box=883,1016,1034,1091 size=700x348
2026-12-02 09:23:08 UTC  CROP  P20 P20_c01.jpg scan_box=1365,1121,1464,1200 size=700x559
2026-12-02 09:23:08 UTC  CROP  P21 P21_c01.jpg scan_box=713,1198,856,1272 size=700x362
2026-12-02 09:23:09 UTC  CROP  P22 P22_c01.jpg scan_box=377,1446,593,1530 size=700x272
2026-12-02 09:23:09 UTC  CROP  P23 P23_c01.jpg scan_box=757,1557,846,1625 size=700x535
2026-12-02 09:23:09 UTC  CROP  P24 P24_c01.jpg scan_box=1275,1569,1447,1635 size=700x269
2026-12-02 09:23:09 UTC  CROP  P25 P25_c01.jpg scan_box=923,1629,1479,1749 size=700x151
2026-12-02 09:23:09 UTC  CROP  P26 P26_c01.jpg scan_box=1494,1700,1600,1760 size=700x396
2026-12-02 09:23:10 UTC  CROP  P27 P27_c01.jpg scan_box=1166,1765,1456,1841 size=700x183
2026-12-02 09:23:10 UTC  CROP  P28 P28_c01.jpg scan_box=779,1821,998,1886 size=700x208
2026-12-02 09:23:10 UTC  CROP  P29 P29_c01.jpg scan_box=1345,1818,1561,1896 size=700x253
2026-12-02 09:23:10 UTC  CROP  P31 P31_c01.jpg scan_box=1183,1878,1338,1937 size=700x266
2026-12-02 09:23:10 UTC  CROP  P33 P33_c01.jpg scan_box=1243,1956,1369,2027 size=700x394
2026-12-02 09:23:10 UTC  CROP  P36 P36_c01.jpg scan_box=985,2039,1072,2095 size=700x451
2026-12-02 09:23:10 UTC  CROP  P37 P37_c01.jpg scan_box=1170,2028,1341,2095 size=700x274
2026-12-02 09:23:11 UTC  CROP  P38 P38_c01.jpg scan_box=290,2079,385,2142 size=700x464
2026-12-02 09:23:11 UTC  CROP  P39 P39_c01.jpg scan_box=575,2078,668,2145 size=700x504
2026-12-02 09:23:11 UTC  CROP  P40 P40_c01.jpg scan_box=727,2081,839,2144 size=700x394
2026-12-02 09:23:11 UTC  CROP  P41 P41_c01.jpg scan_box=19,938,422,1176 size=700x413 on=page.jpg
2026-12-02 09:23:11 UTC  CROP  P42 P42_c01.jpg scan_box=15,1659,265,2127 size=374x700 on=page.jpg
2026-12-02 09:23:11 UTC  CROP  P42 P42_c02.jpg scan_box=19,1203,242,1690 size=321x700 on=page.jpg
2026-12-02 09:25:18 UTC  CROP  P06 P06_c02.jpg scan_box=621,1885,710,1926 size=700x322 on=G05
2026-12-02 09:25:18 UTC  CROP  P41 P41_c02.jpg scan_box=33,976,276,1134 size=700x455
2026-12-02 09:27:07 UTC  CROP  P42 P42_c03.jpg scan_box=95,1214,199,1525 size=234x700 on=page.jpg
2026-12-02 09:29:01 UTC  READINGS  places=36 letters=64 seen_sha256=cc4d2315a570187d1a035c3f08c465224788f936712a52c5f0d62031e73d64ac
2026-12-02 09:36:53 UTC  APPLY  places=36 changed=23 page_sha256=7255cc7fe5ccc7f3e3dce1c5b850aedcdff12e1c3bc921f437405cae70308459 answers_sha256=76c8fb0275010bafe2a338a5ae2c5a96c12569c3078b079fa8005ed44fd7253f unknown_commands=0
2026-12-02 09:36:53 UTC  DONE  all conditions hold
2026-12-02 09:40:31 UTC  DONE  all conditions hold
```
