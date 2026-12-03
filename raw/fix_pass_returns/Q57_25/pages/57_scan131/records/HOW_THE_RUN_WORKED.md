# How the run worked: Q57_25_57_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_25_57_131

Page: cote 57, scan 131. Written by tools/done.py from out/progress.log, 2026-12-03 14:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:47:50 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=31
2026-12-03 14:49:22 UTC  CROP  P01 P01_c01.jpg scan_box=923,109,1134,184 size=700x249
2026-12-03 14:49:23 UTC  CROP  P03 P03_c01.jpg scan_box=626,189,883,318 size=700x351
2026-12-03 14:49:23 UTC  CROP  P07 P07_c01.jpg scan_box=863,425,1234,503 size=700x147
2026-12-03 14:49:23 UTC  CROP  P08 P08_c01.jpg scan_box=268,540,534,641 size=700x266
2026-12-03 14:49:23 UTC  CROP  P08 P08_c02.jpg scan_box=567,540,951,634 size=700x171
2026-12-03 14:49:24 UTC  CROP  P09 P09_c01.jpg scan_box=898,680,1482,772 size=700x110
2026-12-03 14:49:24 UTC  CROP  P10 P10_c01.jpg scan_box=278,916,413,977 size=700x316
2026-12-03 14:49:24 UTC  CROP  P15 P15_c01.jpg scan_box=1416,1223,1538,1302 size=700x453
2026-12-03 14:49:25 UTC  CROP  P17 P17_c01.jpg scan_box=1488,1361,1708,1448 size=700x277
2026-12-03 14:49:25 UTC  CROP  P18 P18_c01.jpg scan_box=1202,1467,1448,1553 size=700x245
2026-12-03 14:49:25 UTC  CROP  P20 P20_c01.jpg scan_box=300,1608,371,1688 size=621x700
2026-12-03 14:49:25 UTC  CROP  P21 P21_c01.jpg scan_box=1283,1562,1366,1642 size=700x675
2026-12-03 14:49:26 UTC  CROP  P22 P22_c01.jpg scan_box=1502,1547,1716,1639 size=700x301
2026-12-03 14:49:26 UTC  CROP  P24 P24_c01.jpg scan_box=315,1763,587,1847 size=700x216
2026-12-03 14:49:26 UTC  CROP  P26 P26_c01.jpg scan_box=1390,1875,1473,1947 size=700x607
2026-12-03 14:49:26 UTC  CROP  P30 P30_c01.jpg scan_box=751,2138,821,2200 size=700x620
2026-12-03 14:49:26 UTC  CROP  P31 P31_c01.jpg scan_box=1041,2140,1708,2216 size=700x80
2026-12-03 14:49:27 UTC  CROP  P33 P33_c01.jpg scan_box=35,1966,345,2163 size=700x445 on=page.jpg
2026-12-03 14:50:07 UTC  CROP  P33 P33_c02.jpg scan_box=74,1970,298,2061 size=700x284 on=page.jpg
2026-12-03 14:50:07 UTC  CROP  P31 P31_c02.jpg scan_box=1420,2142,1721,2213 size=700x165
2026-12-03 14:50:59 UTC  READINGS  places=21 letters=42 seen_sha256=0c5aab7fe15613aeabe2f6075138add05f3c6e5c9abd84dfe71e07dcb88176d8
2026-12-03 14:54:47 UTC  APPLY  places=21 changed=7 page_sha256=a7badd755ac5de2a0ed112f701756a2a6421e5a1b3aa2db3ea6e64f6ed3e540e answers_sha256=f71e53618633f612ad5f78c48575acaf64d1df033c651bdc9d2c5cf8e1819446 unknown_commands=0
2026-12-03 14:54:47 UTC  DONE  all conditions hold
```
