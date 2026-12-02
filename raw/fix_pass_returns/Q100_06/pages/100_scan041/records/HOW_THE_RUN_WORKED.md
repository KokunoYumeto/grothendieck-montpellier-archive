# How the run worked: Q100_06_100_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_06_100_041

Page: cote 100, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:30 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=48
2026-12-02 09:06:11 UTC  CROP  P01 P01_c01.jpg scan_box=505,68,631,141 size=700x406
2026-12-02 09:06:11 UTC  CROP  P02 P02_c01.jpg scan_box=724,57,800,128 size=700x654
2026-12-02 09:06:11 UTC  CROP  P04 P04_c01.jpg scan_box=244,153,320,225 size=700x663
2026-12-02 09:06:12 UTC  CROP  P06 P06_c01.jpg scan_box=1406,108,1490,185 size=700x642
2026-12-02 09:06:12 UTC  CROP  P08 P08_c01.jpg scan_box=873,215,1270,297 size=700x145
2026-12-02 09:06:12 UTC  CROP  P09 P09_c01.jpg scan_box=367,337,510,405 size=700x333
2026-12-02 09:06:12 UTC  CROP  P11 P11_c01.jpg scan_box=377,410,588,502 size=700x305
2026-12-02 09:06:12 UTC  CROP  P12 P12_c01.jpg scan_box=908,350,1354,460 size=700x173
2026-12-02 09:06:12 UTC  CROP  P14 P14_c01.jpg scan_box=472,599,649,668 size=700x273
2026-12-02 09:06:13 UTC  CROP  P17 P17_c01.jpg scan_box=1166,663,1269,730 size=700x455
2026-12-02 09:06:13 UTC  CROP  P23 P23_c01.jpg scan_box=342,1196,679,1275 size=700x164
2026-12-02 09:06:13 UTC  CROP  P24 P24_c01.jpg scan_box=718,1179,865,1258 size=700x376
2026-12-02 09:06:13 UTC  CROP  P25 P25_c01.jpg scan_box=1055,1098,1239,1196 size=700x373
2026-12-02 09:06:13 UTC  CROP  P27 P27_c01.jpg scan_box=1449,1147,1663,1224 size=700x252
2026-12-02 09:06:13 UTC  CROP  P29 P29_c01.jpg scan_box=840,1266,976,1360 size=700x484
2026-12-02 09:06:14 UTC  CROP  P31 P31_c01.jpg scan_box=1486,1285,1668,1349 size=700x246
2026-12-02 09:06:14 UTC  CROP  P34 P34_c01.jpg scan_box=817,1381,1051,1446 size=700x194
2026-12-02 09:06:14 UTC  CROP  P37 P37_c01.jpg scan_box=1162,1441,1327,1510 size=700x293
2026-12-02 09:06:14 UTC  CROP  P39 P39_c01.jpg scan_box=1296,1613,1422,1688 size=700x417
2026-12-02 09:06:15 UTC  CROP  P44 P44_c01.jpg scan_box=345,1892,655,1979 size=700x196
2026-12-02 09:06:15 UTC  CROP  P45 P45_c01.jpg scan_box=843,1906,1525,2003 size=700x100
2026-12-02 09:06:15 UTC  CROP  P46 P46_c01.jpg scan_box=579,1978,769,2038 size=700x221
2026-12-02 09:06:15 UTC  CROP  P47 P47_c01.jpg scan_box=1300,1946,1388,2024 size=700x620
2026-12-02 09:06:15 UTC  CROP  P48 P48_c01.jpg scan_box=380,2017,938,2102 size=700x107
2026-12-02 09:06:15 UTC  CROP  P49 P49_c01.jpg scan_box=21,1490,301,1736 size=700x615
2026-12-02 09:06:15 UTC  CROP  P49 P49_c02.jpg scan_box=22,1660,286,1870 size=700x557
2026-12-02 09:06:16 UTC  CROP  P49 P49_c03.jpg scan_box=21,1794,255,1982 size=700x562
2026-12-02 09:06:16 UTC  CROP  P50 P50_c01.jpg scan_box=89,1985,334,2122 size=700x391
2026-12-02 09:08:31 UTC  CROP  P49 P49_c04.jpg scan_box=19,1900,237,2013 size=700x363
2026-12-02 09:08:31 UTC  CROP  P50 P50_c02.jpg scan_box=89,2014,181,2094 size=700x609
2026-12-02 09:10:06 UTC  READINGS  places=27 letters=54 seen_sha256=d8ef4aa694bf356300449a1ee0923482486fd0bf226dac7af4a982516d0f9f7f
2026-12-02 09:14:47 UTC  CROP  X01 X01_c01.jpg scan_box=611,702,842,767 size=700x197 on=G03
2026-12-02 09:14:47 UTC  CROP  X02 X02_c01.jpg scan_box=1510,1592,1666,1683 size=700x408 on=G05
2026-12-02 09:17:04 UTC  APPLY  places=27 changed=12 page_sha256=37f286b442fe2941ea8604bea9d9c2c7d1f07a5014853b5ae30d6e02108c9031 answers_sha256=2f13cc0a0db3a9c20e29d47e7863086513058c9a3d3ee88e243c3df0b3817889 unknown_commands=0
2026-12-02 09:17:04 UTC  DONE  all conditions hold
2026-12-02 09:19:55 UTC  DONE  all conditions hold
```
