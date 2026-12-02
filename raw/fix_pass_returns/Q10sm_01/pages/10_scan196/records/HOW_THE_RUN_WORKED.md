# How the run worked: Q10sm_01_10_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10sm_01_10_196

Page: cote 10, scan 196. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:49 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=22
2026-12-02 15:48:50 UTC  CROP  P01 P01_c01.jpg scan_box=550,226,883,294 size=700x143
2026-12-02 15:48:50 UTC  CROP  P03 P03_c01.jpg scan_box=610,387,1062,480 size=700x144
2026-12-02 15:48:50 UTC  CROP  P04 P04_c01.jpg scan_box=1265,418,1579,478 size=700x134
2026-12-02 15:48:50 UTC  CROP  P05 P05_c01.jpg scan_box=1110,502,1456,573 size=700x144
2026-12-02 15:48:51 UTC  CROP  P05 P05_c02.jpg scan_box=1358,526,1462,569 size=700x289
2026-12-02 15:48:51 UTC  CROP  P06 P06_c01.jpg scan_box=1294,574,1356,637 size=689x700
2026-12-02 15:48:51 UTC  CROP  P08 P08_c01.jpg scan_box=649,766,963,834 size=700x152
2026-12-02 15:48:51 UTC  CROP  P10 P10_c01.jpg scan_box=1486,838,1561,908 size=700x653
2026-12-02 15:48:51 UTC  CROP  P14 P14_c01.jpg scan_box=1026,1187,1064,1243 size=475x700
2026-12-02 15:48:51 UTC  CROP  P16 P16_c01.jpg scan_box=1292,1478,1671,1624 size=700x270
2026-12-02 15:48:51 UTC  CROP  P18 P18_c01.jpg scan_box=1102,1635,1291,1721 size=700x319
2026-12-02 15:48:52 UTC  CROP  P19 P19_c01.jpg scan_box=1520,1696,1666,1783 size=700x417
2026-12-02 15:48:52 UTC  CROP  P20 P20_c01.jpg scan_box=591,1809,943,1909 size=700x199
2026-12-02 15:48:52 UTC  CROP  P21 P21_c01.jpg scan_box=466,1878,574,1937 size=700x382
2026-12-02 15:50:04 UTC  CROP  P14 P14_c02.jpg scan_box=991,1179,1090,1253 size=700x523
2026-12-02 15:50:04 UTC  CROP  P16 P16_c02.jpg scan_box=1346,1541,1676,1630 size=700x189
2026-12-02 15:51:04 UTC  READINGS  places=13 letters=17 seen_sha256=af97574629baec22c6b02e5e14aa77e2929e295ab83edbc00c716502af23bab8
2026-12-02 15:53:26 UTC  CROP  X01 X01_c01.jpg scan_box=1077,139,1384,207 size=700x155 on=G01
2026-12-02 15:53:26 UTC  CROP  P22 P22_c01.jpg scan_box=1429,1985,1681,2119 size=700x372 on=page.jpg
2026-12-02 15:55:01 UTC  APPLY  places=13 changed=6 page_sha256=8880ef5e380058c8df06c781c8b33ad6125e437fb4d5abcd50016b198ec6fa8c answers_sha256=057f52318c99816b13e7fe78a4afbc5d53feb3572f2b65f059a9015b702aaa4e unknown_commands=0
2026-12-02 15:55:02 UTC  DONE  all conditions hold
```
