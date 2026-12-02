# How the run worked: Q51_03_51_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_03_51_016

Page: cote 51, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:35 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=29
2026-12-02 11:48:24 UTC  CROP  P01 P01_c01.jpg scan_box=283,58,561,166 size=700x272
2026-12-02 11:48:24 UTC  CROP  P02 P02_c01.jpg scan_box=826,109,1024,190 size=700x286
2026-12-02 11:48:25 UTC  CROP  P03 P03_c01.jpg scan_box=403,157,645,262 size=700x304
2026-12-02 11:48:25 UTC  CROP  P04 P04_c01.jpg scan_box=321,289,709,375 size=700x155
2026-12-02 11:48:25 UTC  CROP  P05 P05_c01.jpg scan_box=884,285,1121,359 size=700x219
2026-12-02 11:48:25 UTC  CROP  P06 P06_c01.jpg scan_box=1276,410,1538,498 size=700x235
2026-12-02 11:48:25 UTC  CROP  P07 P07_c01.jpg scan_box=687,459,878,562 size=700x377
2026-12-02 11:48:26 UTC  CROP  P08 P08_c01.jpg scan_box=361,785,645,866 size=700x200
2026-12-02 11:48:26 UTC  CROP  P10 P10_c01.jpg scan_box=566,938,650,1005 size=700x558
2026-12-02 11:48:26 UTC  CROP  P11 P11_c01.jpg scan_box=754,936,903,1007 size=700x334
2026-12-02 11:48:26 UTC  CROP  P16 P16_c01.jpg scan_box=440,1195,611,1265 size=700x287
2026-12-02 11:48:26 UTC  CROP  P17 P17_c01.jpg scan_box=734,1263,1150,1325 size=700x104
2026-12-02 11:48:27 UTC  CROP  P18 P18_c01.jpg scan_box=379,1327,510,1399 size=700x385
2026-12-02 11:48:27 UTC  CROP  P19 P19_c01.jpg scan_box=741,1297,842,1383 size=700x596
2026-12-02 11:48:27 UTC  CROP  P22 P22_c01.jpg scan_box=385,1388,534,1459 size=700x334
2026-12-02 11:48:27 UTC  CROP  P23 P23_c01.jpg scan_box=859,1444,1032,1524 size=700x324
2026-12-02 11:48:27 UTC  CROP  P24 P24_c01.jpg scan_box=1060,1431,1322,1515 size=700x224
2026-12-02 11:48:27 UTC  CROP  P25 P25_c01.jpg scan_box=903,1510,1294,1589 size=700x141
2026-12-02 11:48:27 UTC  CROP  P26 P26_c01.jpg scan_box=409,1598,643,1679 size=700x242
2026-12-02 11:48:28 UTC  CROP  P27 P27_c01.jpg scan_box=1525,1567,1631,1646 size=700x522
2026-12-02 11:48:28 UTC  CROP  P28 P28_c01.jpg scan_box=1312,1642,1452,1718 size=700x380
2026-12-02 11:48:28 UTC  CROP  P29 P29_c01.jpg scan_box=545,1737,716,1818 size=700x332
2026-12-02 11:49:59 UTC  READINGS  places=22 letters=42 seen_sha256=3fb09c2af8b620ab79f661ff88ab0123a7ea877d0d63ad8e2f74ddc354b1bb0a
2026-12-02 11:51:37 UTC  CROP  P11 P11_c02.jpg scan_box=1181,1315,1343,1386 size=700x307 on=G04
2026-12-02 11:51:37 UTC  CROP  P27 P27_c02.jpg scan_box=339,1100,675,1180 size=700x167 on=G03
2026-12-02 11:53:10 UTC  CROP  X01 X01_c01.jpg scan_box=426,1733,698,1819 size=700x221 on=G05
2026-12-02 11:57:55 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 11:58:20 UTC  APPLY  places=22 changed=10 page_sha256=b52813eebb8d26f691c1a0415d501acdc1b7579e1a81973e69990eab814a0475 answers_sha256=af9c58205b7cf47889668ab22b509744977b5b1d28a2492fdf0bb5b2b7f8192e unknown_commands=0
2026-12-02 11:58:20 UTC  DONE  all conditions hold
2026-12-02 12:05:26 UTC  DONE  all conditions hold
```
