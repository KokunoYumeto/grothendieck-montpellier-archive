# How the run worked: Q89_02_89_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_02_89_010

Page: cote 89, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:02 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=17
2026-12-02 12:25:13 UTC  CROP  P01 P01_c01.jpg scan_box=462,56,609,133 size=700x367
2026-12-02 12:25:13 UTC  CROP  P03 P03_c01.jpg scan_box=972,121,1194,220 size=700x312
2026-12-02 12:25:13 UTC  CROP  P04 P04_c01.jpg scan_box=937,209,1042,297 size=700x587
2026-12-02 12:25:14 UTC  CROP  P05 P05_c01.jpg scan_box=174,325,423,425 size=700x281
2026-12-02 12:25:14 UTC  CROP  P06 P06_c01.jpg scan_box=694,432,920,559 size=700x393
2026-12-02 12:25:14 UTC  CROP  P06 P06_c02.jpg scan_box=918,423,1194,557 size=700x340
2026-12-02 12:25:14 UTC  CROP  P07 P07_c01.jpg scan_box=1280,559,1609,647 size=700x187
2026-12-02 12:25:15 UTC  CROP  P08 P08_c01.jpg scan_box=183,685,309,761 size=700x422
2026-12-02 12:25:15 UTC  CROP  P09 P09_c01.jpg scan_box=718,736,930,845 size=700x360
2026-12-02 12:25:15 UTC  CROP  P09 P09_c02.jpg scan_box=940,729,1190,845 size=700x325
2026-12-02 12:25:15 UTC  CROP  P10 P10_c01.jpg scan_box=574,971,923,1080 size=700x219
2026-12-02 12:25:15 UTC  CROP  P10 P10_c02.jpg scan_box=576,1067,958,1178 size=700x203
2026-12-02 12:25:16 UTC  CROP  P11 P11_c01.jpg scan_box=420,1313,771,1442 size=700x257
2026-12-02 12:25:16 UTC  CROP  P12 P12_c01.jpg scan_box=595,1429,744,1571 size=700x667
2026-12-02 12:25:16 UTC  CROP  P12 P12_c02.jpg scan_box=752,1452,898,1521 size=700x331
2026-12-02 12:25:16 UTC  CROP  P13 P13_c01.jpg scan_box=498,1602,684,1688 size=700x324
2026-12-02 12:25:16 UTC  CROP  P13 P13_c02.jpg scan_box=785,1581,1020,1703 size=700x363
2026-12-02 12:25:17 UTC  CROP  P14 P14_c01.jpg scan_box=1263,1701,1447,1827 size=700x479
2026-12-02 12:25:17 UTC  CROP  P15 P15_c01.jpg scan_box=359,1831,443,1916 size=692x700
2026-12-02 12:25:17 UTC  CROP  P16 P16_c01.jpg scan_box=513,1940,661,2009 size=700x326
2026-12-02 12:25:17 UTC  CROP  P17 P17_c01.jpg scan_box=480,2197,804,2310 size=700x244
2026-12-02 12:25:18 UTC  CROP  P17 P17_c02.jpg scan_box=864,2192,1172,2297 size=700x239
2026-12-02 12:26:26 UTC  READINGS  places=16 letters=32 seen_sha256=589828fa1ff58958d14cb8e23242018617a3cd83a1e11d8dbb9c686e4230d090
2026-12-02 12:27:42 UTC  CROP  P15 P15_c02.jpg scan_box=228,1846,355,1913 size=700x369
2026-12-02 12:29:15 UTC  APPLY  places=16 changed=5 page_sha256=849e9b4cbf998df1622a0dc6951b8a3a98e10f439115b3a36b02e0170280ef14 answers_sha256=e0b1b9284dc9e26ca1ece10b78e66362ecfe8fba821e7719a21f5d1414df5e05 unknown_commands=0
2026-12-02 12:29:16 UTC  DONE  all conditions hold
2026-12-02 12:44:48 UTC  DONE  all conditions hold
```
