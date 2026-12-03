# How the run worked: Q156x8_07_156-8_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_07_156-8_036

Page: cote 156-8, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 13:14:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:07:42 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=33
2026-12-03 13:08:47 UTC  CROP  P01 P01_c01.jpg scan_box=474,170,527,229 size=629x700
2026-12-03 13:08:47 UTC  CROP  P02 P02_c01.jpg scan_box=930,172,1373,252 size=700x126
2026-12-03 13:08:47 UTC  CROP  P03 P03_c01.jpg scan_box=261,255,396,310 size=700x285
2026-12-03 13:08:48 UTC  CROP  P04 P04_c01.jpg scan_box=488,238,732,318 size=700x230
2026-12-03 13:08:48 UTC  CROP  P07 P07_c01.jpg scan_box=548,397,623,466 size=700x644
2026-12-03 13:08:48 UTC  CROP  P08 P08_c01.jpg scan_box=781,384,924,454 size=700x343
2026-12-03 13:08:48 UTC  CROP  P11 P11_c01.jpg scan_box=656,464,818,552 size=700x380
2026-12-03 13:08:48 UTC  CROP  P17 P17_c01.jpg scan_box=310,700,903,822 size=700x144
2026-12-03 13:08:48 UTC  CROP  P18 P18_c01.jpg scan_box=1279,785,1585,864 size=700x181
2026-12-03 13:08:48 UTC  CROP  P19 P19_c01.jpg scan_box=1221,862,1554,945 size=700x174
2026-12-03 13:08:48 UTC  CROP  P20 P20_c01.jpg scan_box=410,978,771,1042 size=700x124 on=G03
2026-12-03 13:08:49 UTC  CROP  P21 P21_c01.jpg scan_box=1393,917,1578,992 size=700x284 on=G03
2026-12-03 13:08:49 UTC  CROP  P22 P22_c01.jpg scan_box=302,1128,583,1235 size=700x267 on=G03
2026-12-03 13:08:49 UTC  CROP  P23 P23_c01.jpg scan_box=600,1179,767,1279 size=700x419
2026-12-03 13:08:49 UTC  CROP  P25 P25_c01.jpg scan_box=1186,1242,1504,1362 size=700x264
2026-12-03 13:08:49 UTC  CROP  P26 P26_c01.jpg scan_box=675,1403,1111,1524 size=700x194
2026-12-03 13:08:49 UTC  CROP  P30 P30_c01.jpg scan_box=487,1735,675,1831 size=700x357
2026-12-03 13:08:49 UTC  CROP  P30 P30_c02.jpg scan_box=493,1812,963,1916 size=700x155
2026-12-03 13:08:50 UTC  CROP  P31 P31_c01.jpg scan_box=636,1859,1140,1968 size=700x151
2026-12-03 13:08:50 UTC  CROP  P33 P33_c01.jpg scan_box=539,2108,1070,2210 size=700x134
2026-12-03 13:08:50 UTC  CROP  P33 P33_c02.jpg scan_box=547,2184,1067,2275 size=700x123
2026-12-03 13:08:50 UTC  CROP  P35 P35_c01.jpg scan_box=1114,1807,1664,2267 size=700x585 on=G04
2026-12-03 13:08:50 UTC  CROP  P36 P36_c01.jpg scan_box=1090,2241,1664,2347 size=700x129 on=G04
2026-12-03 13:08:50 UTC  CROP  P37 P37_c01.jpg scan_box=12,1548,334,2002 size=496x700 on=G04
2026-12-03 13:08:50 UTC  CROP  P37 P37_c02.jpg scan_box=19,1879,494,2331 size=700x666 on=G04
2026-12-03 13:11:24 UTC  READINGS  places=22 letters=44 seen_sha256=f28016c19b2db3c30e6c1afb5b63f41187316f79cfe154ad493cdebaed6581d7
2026-12-03 13:12:14 UTC  CROP  P35 P35_c02.jpg scan_box=22,1982,463,2334 size=700x559 on=G04
2026-12-03 13:12:15 UTC  CROP  P36 P36_c02.jpg scan_box=1127,1922,1665,2218 size=700x385 on=G04
2026-12-03 13:14:31 UTC  APPLY  places=22 changed=9 page_sha256=e26d22d689677d4c393a4f3090597e10d40674d4c7285af1a08bda071a0d6f01 answers_sha256=8cc4a11f42fd85ccbace5462ffff6a6fefe25ef2d0c6aadc1c4d03d96df4796c unknown_commands=0
2026-12-03 13:14:31 UTC  DONE  all conditions hold
```
