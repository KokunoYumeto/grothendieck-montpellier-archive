# How the run worked: FIXS10_34_064

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS10_34_064

Page: cote 34, scan 64. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:20:04 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=0
2026-12-01 10:20:54 UTC  CROP  P01 P01_c01.jpg scan_box=244,45,950,194 size=700x148 on=page.jpg
2026-12-01 10:20:54 UTC  CROP  P01 P01_c02.jpg scan_box=900,45,1629,194 size=700x143 on=page.jpg
2026-12-01 10:20:54 UTC  CROP  P03 P03_c01.jpg scan_box=1104,472,1213,547 size=700x482
2026-12-01 10:20:55 UTC  CROP  P06 P06_c01.jpg scan_box=1469,573,1629,650 size=700x337
2026-12-01 10:20:55 UTC  CROP  P06 P06_c02.jpg scan_box=311,714,534,767 size=700x166
2026-12-01 10:20:55 UTC  CROP  P07 P07_c01.jpg scan_box=979,667,1147,736 size=700x288
2026-12-01 10:20:56 UTC  CROP  P10 P10_c01.jpg scan_box=1466,732,1557,809 size=700x592
2026-12-01 10:20:56 UTC  CROP  P11 P11_c01.jpg scan_box=1190,922,1365,982 size=700x240
2026-12-01 10:20:56 UTC  CROP  P12 P12_c01.jpg scan_box=732,1004,1101,1090 size=700x163
2026-12-01 10:21:24 UTC  CROP  P01 P01_c03.jpg scan_box=244,45,736,191 size=700x208 on=page.jpg
2026-12-01 10:21:24 UTC  CROP  P01 P01_c04.jpg scan_box=728,45,1244,191 size=700x198 on=page.jpg
2026-12-01 10:21:25 UTC  CROP  P01 P01_c05.jpg scan_box=1228,45,1625,191 size=700x257 on=page.jpg
2026-12-01 10:21:25 UTC  CROP  P04 P04_c01.jpg scan_box=1155,499,1356,586 size=700x303
2026-12-01 10:21:25 UTC  CROP  P05 P05_c01.jpg scan_box=568,591,655,670 size=700x636
2026-12-01 10:21:26 UTC  CROP  P14 P14_c01.jpg scan_box=530,1304,636,1382 size=700x515
2026-12-01 10:21:26 UTC  CROP  P14 P14_c02.jpg scan_box=259,1452,843,1654 size=700x242 on=page.jpg
2026-12-01 10:21:27 UTC  CROP  P14 P14_c03.jpg scan_box=820,1452,1503,1654 size=700x207 on=page.jpg
2026-12-01 10:21:27 UTC  CROP  P15 P15_c01.jpg scan_box=604,1701,842,1770 size=700x203
2026-12-01 10:21:27 UTC  CROP  P15 P15_c02.jpg scan_box=842,1701,1019,1765 size=700x253
2026-12-01 10:21:28 UTC  CROP  P15 P15_c03.jpg scan_box=1023,1699,1234,1761 size=700x206
2026-12-01 10:21:28 UTC  CROP  P16 P16_c01.jpg scan_box=396,1730,702,1902 size=700x393 on=page.jpg
2026-12-01 10:21:29 UTC  CROP  P16 P16_c02.jpg scan_box=1308,1764,1507,1937 size=700x609 on=page.jpg
2026-12-01 10:21:58 UTC  CROP  P14 P14_c04.jpg scan_box=427,1345,1053,1498 size=700x171 on=page.jpg
2026-12-01 10:21:58 UTC  CROP  P14 P14_c05.jpg scan_box=1037,1338,1629,1502 size=700x194 on=page.jpg
2026-12-01 10:21:58 UTC  CROP  P14 P14_c06.jpg scan_box=251,1547,885,1719 size=700x190 on=page.jpg
2026-12-01 10:21:59 UTC  CROP  P14 P14_c07.jpg scan_box=873,1536,1526,1715 size=700x192 on=page.jpg
2026-12-01 10:21:59 UTC  CROP  P16 P16_c03.jpg scan_box=626,1811,810,1881 size=700x266
2026-12-01 10:21:59 UTC  CROP  P16 P16_c04.jpg scan_box=1214,1816,1284,1878 size=700x620
2026-12-01 10:22:00 UTC  CROP  P16 P16_c05.jpg scan_box=244,1852,896,2108 size=700x275 on=page.jpg
2026-12-01 10:22:00 UTC  CROP  P16 P16_c06.jpg scan_box=884,1822,1564,2127 size=700x314 on=page.jpg
2026-12-01 10:22:00 UTC  CROP  P02 P02_c01.jpg scan_box=693,316,834,419 size=700x511
2026-12-01 10:22:01 UTC  CROP  P13 P13_c01.jpg scan_box=1379,1072,1591,1161 size=700x294
2026-12-01 10:22:29 UTC  REFUSED  readings.py: out/seen.tsv has no full row (what the ink shows, and your reading) for: P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16. Write those rows, then run this again.
2026-12-01 10:22:50 UTC  READINGS  places=16 letters=32 seen_sha256=d7a6ad97e1b2183cf15d14f9adfdf323c29b155250fc6553499a36590f25f6b6
2026-12-01 10:23:58 UTC  CROP  P14 P14_c08.jpg scan_box=685,1263,1560,1459 size=700x157
2026-12-01 10:23:58 UTC  CROP  P14 P14_c09.jpg scan_box=692,1268,1108,1387 size=700x200
2026-12-01 10:23:58 UTC  CROP  P14 P14_c10.jpg scan_box=1107,1258,1565,1377 size=700x182
2026-12-01 10:23:59 UTC  CROP  P16 P16_c07.jpg scan_box=562,1771,827,1887 size=700x306
2026-12-01 10:23:59 UTC  CROP  P06 P06_c03.jpg scan_box=525,682,890,759 size=700x148
2026-12-01 10:25:11 UTC  APPLY-STOPPED  row P16: confidence is ''; write high, medium or low.
2026-12-01 10:25:27 UTC  APPLY  places=16 changed=10 page_sha256=05b386f29fd2e26362ad533f009f4f421bb59a455fed975eac3fc05fec1a7c16 answers_sha256=0db7dac775c398d36db701c1a5c1eaf274af315942bf11ed8e5837939786383f unknown_commands=0
2026-12-01 10:25:46 UTC  CROP  P01 P01_c06.jpg scan_box=293,187,516,267 size=700x251
2026-12-01 10:26:09 UTC  APPLY  places=16 changed=10 page_sha256=c02d6644c0e623bd56707c97b05167de38c437e83cd53e3605279fcf5cd4b6d1 answers_sha256=60037c026866365208da24bf3ebe27f20aa8d000a3584cde62d76ec1e438c92e unknown_commands=0
2026-12-01 10:26:10 UTC  DONE  all conditions hold
2026-12-01 15:21:27 UTC  DONE  all conditions hold
```
