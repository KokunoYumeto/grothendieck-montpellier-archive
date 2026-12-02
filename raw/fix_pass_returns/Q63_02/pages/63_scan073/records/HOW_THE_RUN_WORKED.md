# How the run worked: Q63_02_63_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_02_63_073

Page: cote 63, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:46:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:22:26 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-02 13:25:24 UTC  CROP  P01 P01_c01.jpg scan_box=1208,123,1676,261 size=700x206
2026-12-02 13:25:24 UTC  CROP  P02 P02_c01.jpg scan_box=132,214,416,315 size=700x249
2026-12-02 13:25:24 UTC  CROP  P03 P03_c01.jpg scan_box=697,348,1045,544 size=700x394
2026-12-02 13:25:24 UTC  CROP  P03 P03_c02.jpg scan_box=1146,349,1667,548 size=700x267
2026-12-02 13:25:24 UTC  CROP  P04 P04_c01.jpg scan_box=748,578,1020,669 size=700x234
2026-12-02 13:25:25 UTC  CROP  P05 P05_c01.jpg scan_box=1226,540,1674,664 size=700x194
2026-12-02 13:25:25 UTC  CROP  P06 P06_c01.jpg scan_box=480,818,713,888 size=700x210
2026-12-02 13:25:25 UTC  CROP  P07 P07_c01.jpg scan_box=1061,813,1324,898 size=700x226
2026-12-02 13:25:25 UTC  CROP  P08 P08_c01.jpg scan_box=1282,819,1464,884 size=700x250
2026-12-02 13:25:26 UTC  CROP  P09 P09_c01.jpg scan_box=1412,869,1632,938 size=700x220
2026-12-02 13:25:26 UTC  CROP  P10 P10_c01.jpg scan_box=480,920,553,988 size=700x652
2026-12-02 13:25:26 UTC  CROP  P11 P11_c01.jpg scan_box=549,907,780,979 size=700x218
2026-12-02 13:25:27 UTC  CROP  P12 P12_c01.jpg scan_box=183,1020,716,1112 size=700x121
2026-12-02 13:25:27 UTC  CROP  P12 P12_c02.jpg scan_box=794,1019,944,1093 size=700x345
2026-12-02 13:25:27 UTC  CROP  P14 P14_c01.jpg scan_box=1185,1214,1618,1333 size=700x192
2026-12-02 13:25:27 UTC  CROP  P15 P15_c01.jpg scan_box=638,1300,1076,1427 size=700x203
2026-12-02 13:25:27 UTC  CROP  P16 P16_c01.jpg scan_box=621,1417,957,1570 size=700x319
2026-12-02 13:25:28 UTC  CROP  P16 P16_c02.jpg scan_box=973,1442,1508,1559 size=700x153
2026-12-02 13:25:28 UTC  CROP  P17 P17_c01.jpg scan_box=1159,1529,1519,1655 size=700x245
2026-12-02 13:25:28 UTC  CROP  P20 P20_c01.jpg scan_box=1296,1748,1533,1817 size=700x204
2026-12-02 13:25:28 UTC  CROP  P21 P21_c01.jpg scan_box=621,1830,993,1956 size=700x237
2026-12-02 13:25:28 UTC  CROP  P21 P21_c02.jpg scan_box=896,1937,1232,2031 size=700x196
2026-12-02 13:25:28 UTC  CROP  P23 P23_c01.jpg scan_box=1253,1979,1686,2140 size=700x260 on=page.jpg
2026-12-02 13:26:59 UTC  CROP  P23 P23_c02.jpg scan_box=1178,2071,1358,2145 size=700x288
2026-12-02 13:29:25 UTC  READINGS  places=19 letters=38 seen_sha256=673bb42921905c7246d5837fb059417ea034a8455d11feb2a3757451320851a9
2026-12-02 13:34:27 UTC  CROP  X01 X01_c01.jpg scan_box=1121,541,1401,671 size=700x325 on=G02
2026-12-02 13:36:51 UTC  APPLY  places=19 changed=12 page_sha256=c95e1ca67fec33f6a83f719236ab830e2d250d0daad2e2f02b9a6c1d68621bf4 answers_sha256=375d2f1038c15b0e7f5f797ada04ccf7077681ae9d03c324d9d6bae00a768fb0 unknown_commands=0
2026-12-02 13:36:51 UTC  DONE  all conditions hold
2026-12-02 13:46:45 UTC  DONE  all conditions hold
```
