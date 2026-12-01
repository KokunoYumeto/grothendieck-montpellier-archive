# How the run worked: P78_12_78_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_12_78_060

Page: cote 78, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 18:46:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:39:27 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=25
2026-12-01 18:40:34 UTC  CROP  P01 P01_c01.jpg scan_box=561,60,885,175 size=700x248
2026-12-01 18:40:34 UTC  CROP  P02 P02_c01.jpg scan_box=1202,58,1650,180 size=700x191
2026-12-01 18:40:34 UTC  CROP  P03 P03_c01.jpg scan_box=619,174,718,255 size=700x573
2026-12-01 18:40:35 UTC  CROP  P06 P06_c01.jpg scan_box=514,386,780,467 size=700x213
2026-12-01 18:40:35 UTC  CROP  P07 P07_c01.jpg scan_box=942,367,1141,465 size=700x345
2026-12-01 18:40:35 UTC  CROP  P07 P07_c02.jpg scan_box=1178,352,1656,445 size=700x136
2026-12-01 18:40:36 UTC  CROP  P08 P08_c01.jpg scan_box=729,487,856,582 size=700x524
2026-12-01 18:40:37 UTC  CROP  P10 P10_c01.jpg scan_box=720,964,923,1049 size=700x293
2026-12-01 18:40:38 UTC  CROP  P12 P12_c01.jpg scan_box=501,1166,647,1242 size=700x364
2026-12-01 18:40:39 UTC  CROP  P12 P12_c02.jpg scan_box=657,1166,750,1252 size=700x647
2026-12-01 18:40:40 UTC  CROP  P12 P12_c03.jpg scan_box=758,1158,895,1241 size=700x424
2026-12-01 18:40:41 UTC  CROP  P12 P12_c04.jpg scan_box=489,1254,667,1351 size=700x381
2026-12-01 18:40:42 UTC  CROP  P12 P12_c05.jpg scan_box=752,1250,914,1342 size=700x398
2026-12-01 18:40:42 UTC  CROP  P15 P15_c01.jpg scan_box=965,1331,1078,1425 size=700x582
2026-12-01 18:40:42 UTC  CROP  P17 P17_c01.jpg scan_box=516,1581,748,1717 size=700x410
2026-12-01 18:40:43 UTC  CROP  P17 P17_c02.jpg scan_box=740,1597,961,1751 size=700x488
2026-12-01 18:40:43 UTC  CROP  P17 P17_c03.jpg scan_box=1039,1575,1303,1700 size=700x331
2026-12-01 18:40:44 UTC  CROP  P19 P19_c01.jpg scan_box=999,1853,1150,1956 size=700x477
2026-12-01 18:40:45 UTC  CROP  P21 P21_c01.jpg scan_box=1222,1912,1427,2038 size=700x430
2026-12-01 18:40:45 UTC  CROP  P22 P22_c01.jpg scan_box=656,2054,826,2126 size=700x296
2026-12-01 18:40:46 UTC  CROP  P23 P23_c01.jpg scan_box=487,2113,1418,2250 size=700x103
2026-12-01 18:40:47 UTC  CROP  P24 P24_c01.jpg scan_box=1478,2169,1648,2249 size=700x329
2026-12-01 18:40:47 UTC  CROP  P25 P25_c01.jpg scan_box=1062,2233,1225,2322 size=700x382
2026-12-01 18:40:47 UTC  CROP  P26 P26_c01.jpg scan_box=1228,1427,1657,1594 size=700x272 on=G03
2026-12-01 18:42:13 UTC  CROP  P23 P23_c02.jpg scan_box=763,2109,1408,2173 size=700x69
2026-12-01 18:42:14 UTC  CROP  P26 P26_c02.jpg scan_box=1220,1520,1646,1619 size=700x163 on=G03
2026-12-01 18:42:51 UTC  READINGS  places=22 letters=44 seen_sha256=09eb34feeddfd590f051f91b2fbf141c6b4fc21333b6ed4d651bab4805449be3
2026-12-01 18:46:08 UTC  APPLY  places=22 changed=11 page_sha256=14269fecae1a336e5aed6eb7c1eee46e38ebcb2cf512010468c94e51af0bdd8b answers_sha256=91055feed0ccc94120916391d059a511f5f6e6f83fdda8325ec5f662a48b75f8 unknown_commands=0
2026-12-01 18:46:08 UTC  DONE  all conditions hold
```
