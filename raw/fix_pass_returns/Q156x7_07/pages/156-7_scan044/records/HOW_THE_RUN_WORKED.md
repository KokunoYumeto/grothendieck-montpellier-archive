# How the run worked: Q156x7_07_156-7_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_07_156-7_044

Page: cote 156-7, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:56 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=29
2026-12-03 12:11:34 UTC  CROP  P02 P02_c01.jpg scan_box=591,142,693,194 size=700x357
2026-12-03 12:11:34 UTC  CROP  P03 P03_c01.jpg scan_box=757,207,918,320 size=700x491
2026-12-03 12:11:34 UTC  CROP  P04 P04_c01.jpg scan_box=1152,206,1442,269 size=700x152
2026-12-03 12:11:35 UTC  CROP  P06 P06_c01.jpg scan_box=972,311,1104,370 size=700x313
2026-12-03 12:11:35 UTC  CROP  P08 P08_c01.jpg scan_box=317,388,506,459 size=700x263
2026-12-03 12:11:35 UTC  CROP  P09 P09_c01.jpg scan_box=757,375,925,438 size=700x262
2026-12-03 12:11:35 UTC  CROP  P10 P10_c01.jpg scan_box=1047,356,1280,434 size=700x234
2026-12-03 12:11:35 UTC  CROP  P10 P10_c02.jpg scan_box=1325,361,1663,443 size=700x170
2026-12-03 12:11:35 UTC  CROP  P12 P12_c01.jpg scan_box=1318,741,1411,834 size=700x700
2026-12-03 12:11:35 UTC  CROP  P13 P13_c01.jpg scan_box=1301,949,1605,1031 size=700x189
2026-12-03 12:11:36 UTC  CROP  P14 P14_c01.jpg scan_box=498,1079,589,1144 size=700x500
2026-12-03 12:11:36 UTC  CROP  P15 P15_c01.jpg scan_box=672,1061,1040,1191 size=700x247
2026-12-03 12:11:36 UTC  CROP  P16 P16_c01.jpg scan_box=1060,1104,1314,1180 size=700x209
2026-12-03 12:11:36 UTC  CROP  P17 P17_c01.jpg scan_box=303,1364,585,1449 size=700x211
2026-12-03 12:11:36 UTC  CROP  P18 P18_c01.jpg scan_box=313,1450,591,1539 size=700x224
2026-12-03 12:11:36 UTC  CROP  P19 P19_c01.jpg scan_box=304,1902,453,1973 size=700x334
2026-12-03 12:11:36 UTC  CROP  P20 P20_c01.jpg scan_box=446,1879,602,1964 size=700x381
2026-12-03 12:11:37 UTC  CROP  P21 P21_c01.jpg scan_box=684,1851,848,1945 size=700x401
2026-12-03 12:11:37 UTC  CROP  P22 P22_c01.jpg scan_box=1159,1791,1529,1902 size=700x210
2026-12-03 12:11:37 UTC  CROP  P23 P23_c01.jpg scan_box=1362,1869,1634,1945 size=700x196
2026-12-03 12:11:37 UTC  CROP  P23 P23_c02.jpg scan_box=663,1897,1019,1986 size=700x175
2026-12-03 12:11:37 UTC  CROP  P23 P23_c03.jpg scan_box=675,1959,1179,2074 size=700x160
2026-12-03 12:11:37 UTC  CROP  P24 P24_c01.jpg scan_box=1036,2006,1434,2097 size=700x160
2026-12-03 12:11:37 UTC  CROP  P24 P24_c02.jpg scan_box=1406,1990,1666,2165 size=700x471
2026-12-03 12:11:38 UTC  CROP  P24 P24_c03.jpg scan_box=733,2059,1315,2143 size=700x101
2026-12-03 12:11:38 UTC  CROP  P25 P25_c01.jpg scan_box=760,2130,1070,2215 size=700x192
2026-12-03 12:11:38 UTC  CROP  P26 P26_c01.jpg scan_box=1135,2119,1635,2205 size=700x120
2026-12-03 12:11:38 UTC  CROP  P27 P27_c01.jpg scan_box=294,2248,451,2312 size=700x285
2026-12-03 12:13:41 UTC  READINGS  places=23 letters=45 seen_sha256=a9551be116e102237eb0603c90f17b40be73e260a8ffdf69a90f6a6ce7167ee2
2026-12-03 12:19:17 UTC  APPLY  places=23 changed=11 page_sha256=e4d3b50ae1d4771909fa1db54bd1ed9f077d1245a1e60c53bc357580a82fcaa7 answers_sha256=58064578c3f640863c61bae1e303cb45d3a40645b50f18e282360f313ae3945d unknown_commands=0
2026-12-03 12:19:17 UTC  DONE  all conditions hold
2026-12-03 12:20:05 UTC  DONE  all conditions hold
```
