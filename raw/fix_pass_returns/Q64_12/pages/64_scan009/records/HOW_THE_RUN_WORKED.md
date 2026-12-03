# How the run worked: Q64_12_64_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_12_64_009

Page: cote 64, scan 9. Written by tools/done.py from out/progress.log, 2026-12-03 12:18:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:07:49 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=28
2026-12-03 12:09:14 UTC  CROP  P02 P02_c01.jpg scan_box=1149,231,1237,296 size=700x517
2026-12-03 12:09:15 UTC  CROP  P03 P03_c01.jpg scan_box=1015,675,1196,802 size=700x491
2026-12-03 12:09:15 UTC  CROP  P04 P04_c01.jpg scan_box=346,809,556,888 size=700x263
2026-12-03 12:09:15 UTC  CROP  P05 P05_c01.jpg scan_box=387,1108,533,1185 size=700x369
2026-12-03 12:09:15 UTC  CROP  P06 P06_c01.jpg scan_box=411,1164,526,1231 size=700x408
2026-12-03 12:09:15 UTC  CROP  P07 P07_c01.jpg scan_box=642,1080,978,1162 size=700x171
2026-12-03 12:09:15 UTC  CROP  P08 P08_c01.jpg scan_box=249,1390,575,1473 size=700x178
2026-12-03 12:09:16 UTC  CROP  P14 P14_c01.jpg scan_box=1169,1591,1586,1669 size=700x131
2026-12-03 12:09:16 UTC  CROP  P16 P16_c01.jpg scan_box=1353,1639,1670,1725 size=700x190
2026-12-03 12:09:16 UTC  CROP  P17 P17_c01.jpg scan_box=265,1848,553,1922 size=700x180
2026-12-03 12:09:16 UTC  CROP  P18 P18_c01.jpg scan_box=256,1918,551,1981 size=700x149
2026-12-03 12:09:16 UTC  CROP  P19 P19_c01.jpg scan_box=642,1897,1289,2001 size=700x113
2026-12-03 12:09:16 UTC  CROP  P20 P20_c01.jpg scan_box=1177,1920,1411,2034 size=700x341
2026-12-03 12:09:16 UTC  CROP  P21 P21_c01.jpg scan_box=780,2041,995,2135 size=700x306
2026-12-03 12:09:17 UTC  CROP  P22 P22_c01.jpg scan_box=1017,2091,1152,2161 size=700x363
2026-12-03 12:09:17 UTC  CROP  P23 P23_c01.jpg scan_box=1507,2078,1609,2156 size=700x535
2026-12-03 12:09:17 UTC  CROP  P24 P24_c01.jpg scan_box=714,2151,819,2215 size=700x427
2026-12-03 12:09:17 UTC  CROP  P25 P25_c01.jpg scan_box=1411,2109,1541,2182 size=700x393
2026-12-03 12:09:17 UTC  CROP  P26 P26_c01.jpg scan_box=1577,2093,1666,2139 size=700x362
2026-12-03 12:09:17 UTC  CROP  P27 P27_c01.jpg scan_box=724,2198,833,2268 size=700x450
2026-12-03 12:09:17 UTC  CROP  P28 P28_c01.jpg scan_box=677,2202,1267,2352 size=700x178
2026-12-03 12:09:18 UTC  CROP  P30 P30_c01.jpg scan_box=24,1993,401,2294 size=700x559 on=page.jpg
2026-12-03 12:09:18 UTC  CROP  P31 P31_c01.jpg scan_box=1323,1684,1645,1969 size=700x620 on=page.jpg
2026-12-03 12:11:48 UTC  CROP  P26 P26_c02.jpg scan_box=1583,2143,1655,2186 size=700x418
2026-12-03 12:11:48 UTC  CROP  X01 X01_c01.jpg scan_box=1483,1540,1645,1633 size=700x402 on=G03
2026-12-03 12:11:48 UTC  CROP  X02 X02_c01.jpg scan_box=465,818,569,884 size=700x444 on=G02
2026-12-03 12:12:16 UTC  CROP  X01 X01_c02.jpg scan_box=1453,1524,1599,1629 size=700x503 on=G03
2026-12-03 12:13:16 UTC  READINGS  places=24 letters=45 seen_sha256=0aefabd6991b8f52d34a3939568da0bcf7a0206e3cbcc7625944e909f4b73cf4
2026-12-03 12:18:42 UTC  APPLY  places=24 changed=12 page_sha256=57d889971025d8c4387b6eaa0532cc6b4f1ae8c310dbaf45a9532e8c1acab7b7 answers_sha256=e8e31e9ecdebcec7538c16db49d346de875115e5c8439251c6f4e2ef3150f207 unknown_commands=0
2026-12-03 12:18:42 UTC  DONE  all conditions hold
```
