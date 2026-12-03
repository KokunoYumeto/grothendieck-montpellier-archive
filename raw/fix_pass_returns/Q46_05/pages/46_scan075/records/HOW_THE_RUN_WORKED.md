# How the run worked: Q46_05_46_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_05_46_075

Page: cote 46, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 14:14:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:07:29 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=38
2026-12-03 14:09:07 UTC  CROP  P04 P04_c01.jpg scan_box=314,539,549,617 size=700x232
2026-12-03 14:09:07 UTC  CROP  P06 P06_c01.jpg scan_box=1293,526,1644,629 size=700x205
2026-12-03 14:09:07 UTC  CROP  P09 P09_c01.jpg scan_box=1391,697,1594,794 size=700x334
2026-12-03 14:09:07 UTC  CROP  P13 P13_c01.jpg scan_box=305,927,457,998 size=700x327
2026-12-03 14:09:08 UTC  CROP  P18 P18_c01.jpg scan_box=350,1310,553,1390 size=700x276
2026-12-03 14:09:08 UTC  CROP  P21 P21_c01.jpg scan_box=1396,1459,1668,1532 size=700x188
2026-12-03 14:09:08 UTC  CROP  P22 P22_c01.jpg scan_box=631,1522,834,1590 size=700x234
2026-12-03 14:09:08 UTC  CROP  P22 P22_c02.jpg scan_box=1129,1516,1282,1576 size=700x275
2026-12-03 14:09:08 UTC  CROP  P24 P24_c01.jpg scan_box=1430,1553,1662,1623 size=700x211
2026-12-03 14:09:08 UTC  CROP  P25 P25_c01.jpg scan_box=788,1615,1068,1660 size=700x112
2026-12-03 14:09:08 UTC  CROP  P29 P29_c01.jpg scan_box=1023,1740,1183,1799 size=700x258
2026-12-03 14:09:09 UTC  CROP  P32 P32_c01.jpg scan_box=1292,1835,1346,1884 size=700x635
2026-12-03 14:09:09 UTC  CROP  P33 P33_c01.jpg scan_box=429,1926,713,2024 size=700x242
2026-12-03 14:09:09 UTC  CROP  P35 P35_c01.jpg scan_box=410,2038,479,2086 size=700x487
2026-12-03 14:09:09 UTC  CROP  P36 P36_c01.jpg scan_box=431,2078,545,2136 size=700x356
2026-12-03 14:09:09 UTC  CROP  P37 P37_c01.jpg scan_box=751,2069,1150,2143 size=700x130
2026-12-03 14:09:09 UTC  CROP  P39 P39_c01.jpg scan_box=30,559,264,790 size=700x691
2026-12-03 14:09:09 UTC  CROP  P40 P40_c01.jpg scan_box=19,2096,103,2166 size=700x583
2026-12-03 14:11:13 UTC  READINGS  places=18 letters=33 seen_sha256=b17415f016dd89e29a44fb1e02dfd218b6e8469c7114c014b834d5f2ab72f5d7
2026-12-03 14:12:28 UTC  CROP  P36 P36_c02.jpg scan_box=1036,918,1198,996 size=700x337 on=G03
2026-12-03 14:12:28 UTC  CROP  P35 P35_c02.jpg scan_box=533,2025,627,2090 size=700x484
2026-12-03 14:12:28 UTC  CROP  P14 P14_c01.jpg scan_box=684,926,851,1002 size=700x319
2026-12-03 14:14:32 UTC  APPLY  places=18 changed=9 page_sha256=619cd98d30710e2544a22409af159ebfaae370e436875b7059f5aa78b4341f7b answers_sha256=310c0dcb6b478cc439a7a88d60ec41308b3d1ba5d0e7cd95c66382529e0d9071 unknown_commands=0
2026-12-03 14:14:32 UTC  DONE  all conditions hold
```
