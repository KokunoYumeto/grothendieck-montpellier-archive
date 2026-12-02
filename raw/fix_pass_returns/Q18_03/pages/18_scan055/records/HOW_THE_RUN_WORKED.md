# How the run worked: Q18_03_18_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_03_18_055

Page: cote 18, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:45 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=17
2026-12-02 09:32:28 UTC  CROP  P01 P01_c01.jpg scan_box=232,70,492,164 size=700x253
2026-12-02 09:32:28 UTC  CROP  P02 P02_c01.jpg scan_box=241,198,444,292 size=700x324
2026-12-02 09:32:28 UTC  CROP  P03 P03_c01.jpg scan_box=1249,172,1441,267 size=700x346
2026-12-02 09:32:29 UTC  CROP  P04 P04_c01.jpg scan_box=722,277,1036,389 size=700x250
2026-12-02 09:32:30 UTC  CROP  P04 P04_c02.jpg scan_box=1088,286,1345,415 size=700x351
2026-12-02 09:32:30 UTC  CROP  P05 P05_c01.jpg scan_box=657,460,1059,636 size=700x306
2026-12-02 09:32:31 UTC  CROP  P06 P06_c01.jpg scan_box=441,618,715,722 size=700x266
2026-12-02 09:32:31 UTC  CROP  P07 P07_c01.jpg scan_box=255,692,774,788 size=700x129
2026-12-02 09:32:32 UTC  CROP  P08 P08_c01.jpg scan_box=1297,634,1523,732 size=700x304
2026-12-02 09:32:32 UTC  CROP  P09 P09_c01.jpg scan_box=1566,626,1682,711 size=700x513
2026-12-02 09:32:33 UTC  CROP  P10 P10_c01.jpg scan_box=827,851,1605,980 size=700x116
2026-12-02 09:32:33 UTC  CROP  P11 P11_c01.jpg scan_box=1223,980,1669,1100 size=700x188
2026-12-02 09:32:33 UTC  CROP  P12 P12_c01.jpg scan_box=332,1195,752,1278 size=700x138
2026-12-02 09:32:34 UTC  CROP  P13 P13_c01.jpg scan_box=244,1262,373,1340 size=700x423
2026-12-02 09:32:34 UTC  CROP  P14 P14_c01.jpg scan_box=629,1222,867,1314 size=700x271
2026-12-02 09:32:35 UTC  CROP  P15 P15_c01.jpg scan_box=876,1212,1231,1295 size=700x164
2026-12-02 09:32:35 UTC  CROP  P16 P16_c01.jpg scan_box=530,1318,1042,1493 size=700x239
2026-12-02 09:32:36 UTC  CROP  P16 P16_c02.jpg scan_box=516,1489,1020,1715 size=700x314
2026-12-02 09:32:36 UTC  CROP  P17 P17_c01.jpg scan_box=574,1772,1445,1904 size=700x106
2026-12-02 09:32:37 UTC  CROP  P17 P17_c02.jpg scan_box=656,1914,1145,2042 size=700x183
2026-12-02 09:32:37 UTC  CROP  P17 P17_c03.jpg scan_box=1295,1910,1678,2026 size=700x212
2026-12-02 09:32:37 UTC  CROP  P18 P18_c01.jpg scan_box=823,1164,1656,1270 size=700x89 on=G03
2026-12-02 09:32:38 UTC  CROP  P19 P19_c01.jpg scan_box=1177,1546,1670,1751 size=700x291 on=G03
2026-12-02 09:34:50 UTC  CROP  P16 P16_c03.jpg scan_box=503,1576,745,1746 size=700x492 on=G04
2026-12-02 09:35:30 UTC  READINGS  places=19 letters=38 seen_sha256=52e41c16669fdc30fdbebed41f51370b4aa3f2474bb155812a94ca63a37e6c04
2026-12-02 09:39:43 UTC  APPLY  places=19 changed=10 page_sha256=d1bb02563b2480d46d13d086adde85fcc822ddbb48175ac3124e49d25a1ab225 answers_sha256=875fae905a28d546015f8b2847b7337a999974aa2010f4908fe3594101ebddd3 unknown_commands=0
2026-12-02 09:39:43 UTC  DONE  all conditions hold
2026-12-02 09:43:45 UTC  DONE  all conditions hold
```
