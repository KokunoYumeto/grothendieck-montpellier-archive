# How the run worked: Q87_03_87_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_03_87_015

Page: cote 87, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 10:01:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:41 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=20
2026-12-02 09:27:57 UTC  CROP  P03 P03_c01.jpg scan_box=1311,665,1611,785 size=700x280
2026-12-02 09:27:57 UTC  CROP  P04 P04_c01.jpg scan_box=470,951,626,1030 size=700x354
2026-12-02 09:27:57 UTC  CROP  P05 P05_c01.jpg scan_box=1098,948,1242,1027 size=700x384
2026-12-02 09:27:57 UTC  CROP  P06 P06_c01.jpg scan_box=284,1064,535,1149 size=700x237
2026-12-02 09:27:57 UTC  CROP  P06 P06_c02.jpg scan_box=629,1059,825,1168 size=700x389
2026-12-02 09:27:58 UTC  CROP  P09 P09_c01.jpg scan_box=287,1251,619,1347 size=700x202
2026-12-02 09:27:58 UTC  CROP  P12 P12_c01.jpg scan_box=458,1338,652,1465 size=700x458
2026-12-02 09:27:58 UTC  CROP  P13 P13_c01.jpg scan_box=696,1493,778,1569 size=700x649
2026-12-02 09:27:58 UTC  CROP  P14 P14_c01.jpg scan_box=1540,1624,1622,1709 size=675x700
2026-12-02 09:27:58 UTC  CROP  P15 P15_c01.jpg scan_box=644,1713,789,1807 size=700x454
2026-12-02 09:27:58 UTC  CROP  P16 P16_c01.jpg scan_box=1034,1724,1132,1797 size=700x521
2026-12-02 09:27:59 UTC  CROP  P17 P17_c01.jpg scan_box=1396,1806,1524,1888 size=700x448
2026-12-02 09:27:59 UTC  CROP  P18 P18_c01.jpg scan_box=409,2048,545,2158 size=700x566
2026-12-02 09:27:59 UTC  CROP  P19 P19_c01.jpg scan_box=1296,1995,1486,2112 size=700x431
2026-12-02 09:27:59 UTC  CROP  P20 P20_c01.jpg scan_box=908,2282,1320,2354 size=700x122
2026-12-02 09:29:42 UTC  READINGS  places=14 letters=26 seen_sha256=c20fec3d3612c2faa3cc0f16b3597ad60c712ec83749e3f7d02029878c3ee0ce
2026-12-02 09:37:53 UTC  APPLY  places=14 changed=8 page_sha256=bd8dccfcfc3b5b71859392ba9b8aabf8ae00145bb5c4729fc606a33c0da83df1 answers_sha256=b13798cdf9224efb64b78eebe92ea24266e7eb1a45786834115a0c962be9cdef unknown_commands=0
2026-12-02 09:37:53 UTC  DONE  all conditions hold
2026-12-02 10:01:39 UTC  DONE  all conditions hold
```
