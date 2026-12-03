# How the run worked: Q156x8_07_156-8_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_07_156-8_035

Page: cote 156-8, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 13:07:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:01:15 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-03 13:02:09 UTC  CROP  P02 P02_c01.jpg scan_box=1327,325,1555,395 size=700x215
2026-12-03 13:02:09 UTC  CROP  P03 P03_c01.jpg scan_box=439,447,788,517 size=700x140
2026-12-03 13:02:09 UTC  CROP  P04 P04_c01.jpg scan_box=1027,438,1255,485 size=700x144
2026-12-03 13:02:09 UTC  CROP  P06 P06_c01.jpg scan_box=801,747,1178,868 size=700x225
2026-12-03 13:02:09 UTC  CROP  P07 P07_c01.jpg scan_box=1238,844,1643,964 size=700x207
2026-12-03 13:02:10 UTC  CROP  P08 P08_c01.jpg scan_box=789,1080,1024,1175 size=700x283
2026-12-03 13:02:10 UTC  CROP  P09 P09_c01.jpg scan_box=318,1174,431,1248 size=700x458
2026-12-03 13:02:10 UTC  CROP  P10 P10_c01.jpg scan_box=362,1324,1071,1419 size=700x94
2026-12-03 13:02:10 UTC  CROP  P11 P11_c01.jpg scan_box=734,1336,1371,1449 size=700x124
2026-12-03 13:02:10 UTC  CROP  P12 P12_c01.jpg scan_box=850,1462,1030,1565 size=700x401
2026-12-03 13:02:11 UTC  CROP  P13 P13_c01.jpg scan_box=1004,1555,1243,1661 size=700x310
2026-12-03 13:02:11 UTC  CROP  P15 P15_c01.jpg scan_box=1248,1610,1661,1722 size=700x190
2026-12-03 13:02:11 UTC  CROP  P16 P16_c01.jpg scan_box=971,1713,1240,1827 size=700x297
2026-12-03 13:02:11 UTC  CROP  P18 P18_c01.jpg scan_box=985,1785,1181,1857 size=700x257
2026-12-03 13:02:11 UTC  CROP  P19 P19_c01.jpg scan_box=1296,1789,1517,1866 size=700x244
2026-12-03 13:02:11 UTC  CROP  P20 P20_c01.jpg scan_box=791,1931,1392,2003 size=700x84
2026-12-03 13:02:12 UTC  CROP  P21 P21_c01.jpg scan_box=446,1985,1025,2091 size=700x128
2026-12-03 13:02:12 UTC  CROP  P22 P22_c01.jpg scan_box=633,2140,744,2209 size=700x435
2026-12-03 13:02:12 UTC  CROP  P23 P23_c01.jpg scan_box=756,2091,1497,2186 size=700x90
2026-12-03 13:02:12 UTC  CROP  P24 P24_c01.jpg scan_box=785,2171,941,2227 size=700x251
2026-12-03 13:03:23 UTC  CROP  P20 P20_c02.jpg scan_box=1141,1890,1378,1986 size=700x284
2026-12-03 13:03:23 UTC  CROP  P11 P11_c02.jpg scan_box=1154,1323,1351,1411 size=700x313
2026-12-03 13:03:24 UTC  CROP  P08 P08_c02.jpg scan_box=323,1082,504,1193 size=700x429
2026-12-03 13:04:10 UTC  READINGS  places=20 letters=40 seen_sha256=83c65753152450f9d16a00606d4e345295a536a3fb79bf29225cef92c149062d
2026-12-03 13:05:45 UTC  CROP  P23 P23_c02.jpg scan_box=763,2126,862,2184 size=700x410
2026-12-03 13:06:01 UTC  CROP  X01 X01_c01.jpg scan_box=1188,1543,1542,1709 size=700x328 on=G04
2026-12-03 13:07:41 UTC  APPLY  places=20 changed=6 page_sha256=6bf98c00fffff225d5612b0062a16d276d73fee53277099f50e66898405e0208 answers_sha256=5f534e0b67b66c5a4b11316eeb9e7cb14def68ec4e958aa282fc0f8951fd8315 unknown_commands=0
2026-12-03 13:07:41 UTC  DONE  all conditions hold
```
