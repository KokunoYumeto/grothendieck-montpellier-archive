# How the run worked: Q161x2_01_161-2_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_01_161-2_006

Page: cote 161-2, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |
| kept, without a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:42 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=42
2026-12-02 08:08:49 UTC  CROP  P01 P01_c01.jpg scan_box=653,272,743,325 size=700x412
2026-12-02 08:08:49 UTC  CROP  P02 P02_c01.jpg scan_box=1353,258,1427,319 size=700x577
2026-12-02 08:08:50 UTC  CROP  P03 P03_c01.jpg scan_box=474,337,672,411 size=700x262
2026-12-02 08:08:50 UTC  CROP  P03 P03_c02.jpg scan_box=708,337,794,409 size=700x586
2026-12-02 08:08:50 UTC  CROP  P04 P04_c01.jpg scan_box=708,386,964,479 size=700x254
2026-12-02 08:08:50 UTC  CROP  P06 P06_c01.jpg scan_box=288,479,597,556 size=700x174
2026-12-02 08:08:50 UTC  CROP  P08 P08_c01.jpg scan_box=500,582,578,628 size=700x413
2026-12-02 08:08:50 UTC  CROP  P09 P09_c01.jpg scan_box=830,552,950,624 size=700x420
2026-12-02 08:08:50 UTC  CROP  P11 P11_c01.jpg scan_box=449,638,613,711 size=700x312
2026-12-02 08:08:51 UTC  CROP  P11 P11_c02.jpg scan_box=1046,628,1399,698 size=700x139
2026-12-02 08:08:51 UTC  CROP  P12 P12_c01.jpg scan_box=601,647,692,729 size=700x631
2026-12-02 08:08:51 UTC  CROP  P13 P13_c01.jpg scan_box=464,773,668,855 size=700x281
2026-12-02 08:08:51 UTC  CROP  P14 P14_c01.jpg scan_box=892,967,1642,1091 size=700x116
2026-12-02 08:08:51 UTC  CROP  P15 P15_c01.jpg scan_box=1403,1029,1666,1170 size=700x375
2026-12-02 08:08:51 UTC  CROP  P16 P16_c01.jpg scan_box=314,1115,491,1208 size=700x368
2026-12-02 08:08:52 UTC  CROP  P17 P17_c01.jpg scan_box=320,1174,597,1258 size=700x212
2026-12-02 08:08:52 UTC  CROP  P17 P17_c02.jpg scan_box=758,1248,1199,1320 size=700x114
2026-12-02 08:08:52 UTC  CROP  P17 P17_c03.jpg scan_box=1253,1174,1500,1258 size=700x238
2026-12-02 08:08:52 UTC  CROP  P19 P19_c01.jpg scan_box=314,1413,648,1499 size=700x180
2026-12-02 08:08:52 UTC  CROP  P20 P20_c01.jpg scan_box=654,1408,833,1467 size=700x231
2026-12-02 08:08:52 UTC  CROP  P26 P26_c01.jpg scan_box=1083,1594,1230,1653 size=700x281
2026-12-02 08:08:52 UTC  CROP  P28 P28_c01.jpg scan_box=857,1672,1001,1734 size=700x301
2026-12-02 08:08:53 UTC  CROP  P30 P30_c01.jpg scan_box=729,1717,971,1786 size=700x200
2026-12-02 08:08:53 UTC  CROP  P33 P33_c01.jpg scan_box=804,1794,899,1870 size=700x560
2026-12-02 08:08:53 UTC  CROP  P34 P34_c01.jpg scan_box=894,1797,1242,1880 size=700x167
2026-12-02 08:08:53 UTC  CROP  P38 P38_c01.jpg scan_box=811,1981,923,2064 size=700x519
2026-12-02 08:08:53 UTC  CROP  P41 P41_c01.jpg scan_box=1045,2022,1292,2086 size=700x181
2026-12-02 08:08:53 UTC  CROP  P42 P42_c01.jpg scan_box=897,2061,966,2125 size=700x649
2026-12-02 08:09:34 UTC  CROP  P14 P14_c02.jpg scan_box=1026,1003,1623,1059 size=700x66
2026-12-02 08:09:34 UTC  CROP  P11 P11_c03.jpg scan_box=230,627,453,704 size=700x242
2026-12-02 08:10:46 UTC  READINGS  places=31 letters=62 seen_sha256=fa1dc4b4978f4411c66ec18447e4290bd48fc00cdb6dd4c3d99db42a4da89086
2026-12-02 08:12:10 UTC  CROP  P15 P15_c02.jpg scan_box=1431,1031,1498,1090 size=700x616
2026-12-02 08:12:10 UTC  CROP  P33 P33_c02.jpg scan_box=781,1797,908,1873 size=700x419
2026-12-02 08:12:10 UTC  CROP  X01 X01_c01.jpg scan_box=650,1666,912,1729 size=700x168 on=G05
2026-12-02 08:12:11 UTC  CROP  X02 X02_c01.jpg scan_box=1210,1819,1687,1882 size=700x92 on=G05
2026-12-02 08:13:53 UTC  CROP  X03 X03_c01.jpg scan_box=886,965,1363,1098 size=700x195 on=G03
2026-12-02 08:16:27 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:17:31 UTC  CROP  X01 X01_c02.jpg scan_box=1114,1012,1348,1096 size=700x251 on=G03
2026-12-02 08:17:31 UTC  APPLY  places=31 changed=13 page_sha256=906a91e859e53cfd50f2b032b17cf8d8c82687b8b344a93bee15d862733d17fc answers_sha256=16b053c63ee5083f6d93ce44eaa365f5901108519883372a44670129d09622ac unknown_commands=0
2026-12-02 08:17:31 UTC  DONE  all conditions hold
2026-12-02 09:14:07 UTC  DONE  all conditions hold
```
