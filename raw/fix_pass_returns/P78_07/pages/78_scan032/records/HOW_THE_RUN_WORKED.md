# How the run worked: P78_07_78_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_07_78_032

Page: cote 78, scan 32. Written by tools/done.py from out/progress.log, 2026-12-01 18:37:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:32:16 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=25
2026-12-01 18:33:12 UTC  CROP  P02 P02_c01.jpg scan_box=509,158,762,234 size=700x210
2026-12-01 18:33:12 UTC  CROP  P03 P03_c01.jpg scan_box=836,200,1052,297 size=700x314
2026-12-01 18:33:12 UTC  CROP  P04 P04_c01.jpg scan_box=456,411,691,490 size=700x235
2026-12-01 18:33:13 UTC  CROP  P06 P06_c01.jpg scan_box=618,577,918,654 size=700x180
2026-12-01 18:33:13 UTC  CROP  P07 P07_c01.jpg scan_box=1362,684,1597,772 size=700x262
2026-12-01 18:33:13 UTC  CROP  P09 P09_c01.jpg scan_box=853,787,1084,861 size=700x224
2026-12-01 18:33:14 UTC  CROP  P12 P12_c01.jpg scan_box=336,1146,463,1228 size=700x452
2026-12-01 18:33:14 UTC  CROP  P13 P13_c01.jpg scan_box=772,1144,985,1239 size=700x312
2026-12-01 18:33:14 UTC  CROP  P14 P14_c01.jpg scan_box=1272,1242,1470,1338 size=700x339
2026-12-01 18:33:15 UTC  CROP  P16 P16_c01.jpg scan_box=1318,1508,1620,1599 size=700x211
2026-12-01 18:33:15 UTC  CROP  P17 P17_c01.jpg scan_box=880,1620,1190,1723 size=700x233
2026-12-01 18:33:16 UTC  CROP  P18 P18_c01.jpg scan_box=320,1746,694,1844 size=700x183
2026-12-01 18:33:16 UTC  CROP  P19 P19_c01.jpg scan_box=1200,1718,1474,1817 size=700x253
2026-12-01 18:33:17 UTC  CROP  P20 P20_c01.jpg scan_box=850,1814,1032,1908 size=700x362
2026-12-01 18:33:18 UTC  CROP  P21 P21_c01.jpg scan_box=1398,1794,1546,1866 size=700x341
2026-12-01 18:33:18 UTC  CROP  P22 P22_c01.jpg scan_box=353,2023,498,2139 size=700x560 on=G05
2026-12-01 18:33:19 UTC  CROP  P23 P23_c01.jpg scan_box=1149,2025,1306,2103 size=700x348 on=G05
2026-12-01 18:33:19 UTC  CROP  P25 P25_c01.jpg scan_box=364,2226,801,2330 size=700x167
2026-12-01 18:33:20 UTC  CROP  P26 P26_c01.jpg scan_box=12,1576,452,2261 size=450x700 on=G04
2026-12-01 18:34:06 UTC  CROP  P18 P18_c02.jpg scan_box=732,1738,858,1797 size=700x328
2026-12-01 18:34:07 UTC  CROP  P09 P09_c02.jpg scan_box=1084,780,1265,863 size=700x321
2026-12-01 18:34:52 UTC  READINGS  places=21 letters=42 seen_sha256=b012fa34579b6459739698af0a7620c18e7bb77b908811e913fd52d9dffdbbbc
2026-12-01 18:35:39 UTC  CROP  P25 P25_c02.jpg scan_box=820,2229,1134,2297 size=700x152
2026-12-01 18:35:39 UTC  CROP  P26 P26_c02.jpg scan_box=29,1865,220,2009 size=700x528 on=G04
2026-12-01 18:37:07 UTC  APPLY  places=21 changed=6 page_sha256=d8a14b314e8251b8b0ca0f197427f20e38cfc4f293146c94e6944fdad655f62a answers_sha256=dcad8994b761facd6db9926e34c4e800f95dc985d463f9946387c119b1974c23 unknown_commands=0
2026-12-01 18:37:08 UTC  DONE  all conditions hold
```
