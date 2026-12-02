# How the run worked: P79_21_79_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_21_79_226

Page: cote 79, scan 226. Written by tools/done.py from out/progress.log, 2026-12-02 08:34:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:49 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=27
2026-12-02 08:13:02 UTC  CROP  P01 P01_c01.jpg scan_box=508,55,705,125 size=700x249
2026-12-02 08:13:02 UTC  CROP  P02 P02_c01.jpg scan_box=692,227,1092,327 size=700x175
2026-12-02 08:13:02 UTC  CROP  P02 P02_c02.jpg scan_box=962,166,1213,261 size=700x265
2026-12-02 08:13:02 UTC  CROP  P02 P02_c03.jpg scan_box=1358,225,1582,325 size=700x312
2026-12-02 08:13:02 UTC  CROP  P03 P03_c01.jpg scan_box=797,557,1024,644 size=700x268
2026-12-02 08:13:03 UTC  CROP  P03 P03_c02.jpg scan_box=1300,560,1557,660 size=700x272
2026-12-02 08:13:03 UTC  CROP  P04 P04_c01.jpg scan_box=1023,692,1235,777 size=700x281
2026-12-02 08:13:03 UTC  CROP  P05 P05_c01.jpg scan_box=1339,690,1521,754 size=700x246
2026-12-02 08:13:03 UTC  CROP  P07 P07_c01.jpg scan_box=703,802,769,855 size=700x562
2026-12-02 08:13:03 UTC  CROP  P08 P08_c01.jpg scan_box=390,910,583,986 size=700x276
2026-12-02 08:13:03 UTC  CROP  P09 P09_c01.jpg scan_box=1090,879,1164,964 size=609x700
2026-12-02 08:13:03 UTC  CROP  P10 P10_c01.jpg scan_box=1161,890,1326,984 size=700x399
2026-12-02 08:13:04 UTC  CROP  P11 P11_c01.jpg scan_box=556,998,833,1108 size=700x278
2026-12-02 08:13:04 UTC  CROP  P11 P11_c02.jpg scan_box=1067,982,1474,1099 size=700x201
2026-12-02 08:13:04 UTC  CROP  P12 P12_c01.jpg scan_box=882,1302,1154,1402 size=700x257
2026-12-02 08:13:04 UTC  CROP  P13 P13_c01.jpg scan_box=1341,1272,1425,1410 size=426x700
2026-12-02 08:13:04 UTC  CROP  P16 P16_c01.jpg scan_box=989,1447,1052,1522 size=588x700
2026-12-02 08:13:04 UTC  CROP  P19 P19_c01.jpg scan_box=824,1622,926,1699 size=700x528
2026-12-02 08:13:05 UTC  CROP  P20 P20_c01.jpg scan_box=1114,1549,1301,1647 size=700x367
2026-12-02 08:13:05 UTC  CROP  P21 P21_c01.jpg scan_box=1204,1670,1400,1747 size=700x275
2026-12-02 08:13:05 UTC  CROP  P23 P23_c01.jpg scan_box=1431,1714,1628,1823 size=700x387
2026-12-02 08:13:05 UTC  CROP  P24 P24_c01.jpg scan_box=273,1973,406,2038 size=700x342
2026-12-02 08:13:05 UTC  CROP  P25 P25_c01.jpg scan_box=1230,2091,1387,2149 size=700x259
2026-12-02 08:13:05 UTC  CROP  P26 P26_c01.jpg scan_box=524,2147,923,2233 size=700x151
2026-12-02 08:13:05 UTC  CROP  P27 P27_c01.jpg scan_box=650,2235,1253,2338 size=700x120
2026-12-02 08:13:06 UTC  CROP  P28 P28_c01.jpg scan_box=25,875,482,1198 size=700x495 on=G03
2026-12-02 08:13:06 UTC  CROP  P28 P28_c02.jpg scan_box=12,1058,293,1384 size=603x700 on=G03
2026-12-02 08:13:45 UTC  CROP  P18 P18_c01.jpg scan_box=261,1637,537,1721 size=700x213
2026-12-02 08:14:35 UTC  READINGS  places=23 letters=45 seen_sha256=ff97c8bad7869a1bef426d1ea32ea803fd6acb0569b87e37652f076fa3e888b2
2026-12-02 08:16:14 UTC  CROP  X01 X01_c01.jpg scan_box=318,1128,475,1203 size=700x334 on=G03
2026-12-02 08:16:14 UTC  CROP  X02 X02_c01.jpg scan_box=644,1098,848,1187 size=700x305 on=G03
2026-12-02 08:16:14 UTC  CROP  X03 X03_c01.jpg scan_box=1236,1599,1448,1689 size=700x297 on=G04
2026-12-02 08:16:14 UTC  CROP  X04 X04_c01.jpg scan_box=639,1927,775,1994 size=700x345 on=G05
2026-12-02 08:18:07 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:18:24 UTC  APPLY  places=23 changed=16 page_sha256=1904f6672c021594d234849ba370e2186ca2ed545afc156998e82ff7b86de7b7 answers_sha256=a2f9c6e3c650a78796a5fae008a98410c526e91ca9eada22a77984979d908a69 unknown_commands=0
2026-12-02 08:18:24 UTC  DONE  all conditions hold
2026-12-02 08:28:37 UTC  APPLY  places=23 changed=16 page_sha256=66b92461dd93f387cd06d3531fde26baf3fae06da82ec9f7fc2012569c52fb5a answers_sha256=1ff7e98434c079ea62ba886a639bb4bb44dd038841fb94da8c1bca64a16c728c unknown_commands=0
2026-12-02 08:28:37 UTC  DONE  all conditions hold
2026-12-02 08:34:03 UTC  DONE  all conditions hold
```
