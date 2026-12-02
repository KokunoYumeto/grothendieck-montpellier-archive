# How the run worked: Q23_03_23_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_03_23_032

Page: cote 23, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:34 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=24
2026-12-02 12:35:42 UTC  CROP  P01 P01_c01.jpg scan_box=1373,64,1628,168 size=700x285
2026-12-02 12:35:42 UTC  CROP  P03 P03_c01.jpg scan_box=933,157,1192,233 size=700x205
2026-12-02 12:35:42 UTC  CROP  P04 P04_c01.jpg scan_box=347,279,499,344 size=700x299
2026-12-02 12:35:42 UTC  CROP  P06 P06_c01.jpg scan_box=927,289,1016,334 size=700x354
2026-12-02 12:35:42 UTC  CROP  P07 P07_c01.jpg scan_box=1316,613,1453,715 size=700x521
2026-12-02 12:35:42 UTC  CROP  P07 P07_c02.jpg scan_box=999,880,1296,961 size=700x191
2026-12-02 12:35:43 UTC  CROP  P08 P08_c01.jpg scan_box=363,976,457,1040 size=700x477
2026-12-02 12:35:43 UTC  CROP  P10 P10_c01.jpg scan_box=1441,930,1728,1039 size=700x266
2026-12-02 12:35:43 UTC  CROP  P12 P12_c01.jpg scan_box=1005,1120,1108,1179 size=700x401
2026-12-02 12:35:43 UTC  CROP  P13 P13_c01.jpg scan_box=1155,1308,1406,1385 size=700x215
2026-12-02 12:35:43 UTC  CROP  P14 P14_c01.jpg scan_box=1346,1435,1415,1489 size=700x548
2026-12-02 12:35:43 UTC  CROP  P15 P15_c01.jpg scan_box=1548,1418,1729,1527 size=700x422
2026-12-02 12:35:44 UTC  CROP  P19 P19_c01.jpg scan_box=701,1735,930,1796 size=700x186
2026-12-02 12:35:44 UTC  CROP  P20 P20_c01.jpg scan_box=1388,1697,1648,1810 size=700x304
2026-12-02 12:35:44 UTC  CROP  P21 P21_c01.jpg scan_box=375,1923,710,1977 size=700x113 on=G05
2026-12-02 12:35:44 UTC  CROP  P22 P22_c01.jpg scan_box=1597,1936,1706,1992 size=700x360 on=G05
2026-12-02 12:35:44 UTC  CROP  P23 P23_c01.jpg scan_box=818,1994,979,2073 size=700x343
2026-12-02 12:35:44 UTC  CROP  P24 P24_c01.jpg scan_box=1278,2132,1406,2211 size=700x432
2026-12-02 12:36:49 UTC  CROP  P07 P07_c03.jpg scan_box=1170,886,1280,957 size=700x452
2026-12-02 12:36:49 UTC  CROP  P07 P07_c04.jpg scan_box=299,475,1377,591 size=700x75 on=page.jpg
2026-12-02 12:37:44 UTC  READINGS  places=17 letters=34 seen_sha256=49e2db5337822582653d5439685e4f5d1a2f5c4beb9652924421c1d0af0701ff
2026-12-02 12:40:29 UTC  APPLY  places=17 changed=8 page_sha256=866a4d1f52d92f9721866ab5152d8cac5c9158644a1def5fd9905d30cf7f574b answers_sha256=e3c5f0c0a68773f01ae0d8370f4d4059bca063f4f30a6f2298e1a8e0e87781eb unknown_commands=0
2026-12-02 12:40:29 UTC  DONE  all conditions hold
2026-12-02 12:44:04 UTC  DONE  all conditions hold
```
