# How the run worked: Q76_02_76_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_02_76_010

Page: cote 76, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:28 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=30
2026-12-02 11:38:43 UTC  CROP  P07 P07_c01.jpg scan_box=309,515,386,576 size=700x555
2026-12-02 11:38:43 UTC  CROP  P08 P08_c01.jpg scan_box=439,552,748,646 size=700x213
2026-12-02 11:38:43 UTC  CROP  P09 P09_c01.jpg scan_box=625,526,1022,640 size=700x201
2026-12-02 11:38:43 UTC  CROP  P14 P14_c01.jpg scan_box=1068,643,1287,718 size=700x240
2026-12-02 11:38:43 UTC  CROP  P16 P16_c01.jpg scan_box=321,796,677,879 size=700x163
2026-12-02 11:38:43 UTC  CROP  P17 P17_c01.jpg scan_box=743,871,899,956 size=700x381
2026-12-02 11:38:44 UTC  CROP  P18 P18_c01.jpg scan_box=1009,897,1158,961 size=700x301
2026-12-02 11:38:44 UTC  CROP  P21 P21_c01.jpg scan_box=330,1056,615,1130 size=700x182
2026-12-02 11:38:44 UTC  CROP  P23 P23_c01.jpg scan_box=942,1109,1495,1194 size=700x108 on=G04
2026-12-02 11:38:44 UTC  CROP  P24 P24_c01.jpg scan_box=953,1154,1496,1290 size=700x175
2026-12-02 11:38:44 UTC  CROP  P25 P25_c01.jpg scan_box=558,1235,820,1331 size=700x256
2026-12-02 11:38:44 UTC  CROP  P26 P26_c01.jpg scan_box=253,1329,528,1514 size=700x471
2026-12-02 11:38:45 UTC  CROP  P27 P27_c01.jpg scan_box=819,1289,1154,1367 size=700x163
2026-12-02 11:38:45 UTC  CROP  P27 P27_c02.jpg scan_box=819,1353,1306,1584 size=700x332
2026-12-02 11:38:45 UTC  CROP  P28 P28_c01.jpg scan_box=822,1313,1290,1587 size=700x410
2026-12-02 11:38:45 UTC  CROP  P29 P29_c01.jpg scan_box=811,1604,1331,1847 size=700x327 on=G05
2026-12-02 11:38:46 UTC  CROP  P30 P30_c01.jpg scan_box=720,1840,1118,2082 size=700x426 on=G06
2026-12-02 11:38:46 UTC  CROP  P31 P31_c01.jpg scan_box=158,510,302,1190 size=148x700 on=page.jpg
2026-12-02 11:39:32 UTC  CROP  P28 P28_c02.jpg scan_box=761,1601,1342,1846 size=700x295 on=G05
2026-12-02 11:39:32 UTC  CROP  P29 P29_c02.jpg scan_box=721,1843,1120,2076 size=700x409 on=G06
2026-12-02 11:39:32 UTC  CROP  P30 P30_c02.jpg scan_box=221,1985,436,2153 size=700x547 on=G06
2026-12-02 11:39:32 UTC  CROP  P23 P23_c02.jpg scan_box=1236,1119,1495,1193 size=700x200 on=G04
2026-12-02 11:39:33 UTC  CROP  P24 P24_c02.jpg scan_box=965,1159,1278,1287 size=700x286 on=G04
2026-12-02 11:40:58 UTC  READINGS  places=17 letters=33 seen_sha256=cba6923c48288e3782d6e80cd82a040f8937c5ed653d55b2445adf266c190a91
2026-12-02 11:43:32 UTC  CROP  P31 P31_c02.jpg scan_box=950,1151,1497,1292 size=700x180 on=G04
2026-12-02 11:43:33 UTC  CROP  X01 X01_c01.jpg scan_box=228,1050,367,1195 size=671x700 on=G04
2026-12-02 11:45:37 UTC  APPLY  places=17 changed=8 page_sha256=a7ef1bb512b8f0611a477481474758a11c202826526a3205e23f22932405ffc6 answers_sha256=22e71f77a77486bd6e93a25e99a117222b15d867816e8afa676e371a9dabc162 unknown_commands=0
2026-12-02 11:45:37 UTC  DONE  all conditions hold
2026-12-02 12:02:33 UTC  DONE  all conditions hold
```
