# How the run worked: Q8_82_8_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_82_8_030

Page: cote 8, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 25 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:27:49 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=11
2026-12-02 09:29:14 UTC  CROP  P01 P01_c01.jpg scan_box=319,26,456,137 size=700x567 on=page
2026-12-02 09:29:14 UTC  CROP  P02 P02_c01.jpg scan_box=455,129,661,258 size=700x438 on=page
2026-12-02 09:29:14 UTC  CROP  P04 P04_c01.jpg scan_box=877,136,1022,293 size=646x700 on=page
2026-12-02 09:29:14 UTC  CROP  P05 P05_c01.jpg scan_box=1052,30,1227,194 size=700x656 on=page
2026-12-02 09:29:14 UTC  CROP  P07 P07_c01.jpg scan_box=1207,45,1345,220 size=552x700 on=page
2026-12-02 09:29:14 UTC  CROP  P08 P08_c01.jpg scan_box=1215,45,1337,205 size=534x700 on=page
2026-12-02 09:29:15 UTC  CROP  P09 P09_c01.jpg scan_box=767,448,927,559 size=700x486 on=page
2026-12-02 09:29:15 UTC  CROP  P10 P10_c01.jpg scan_box=1348,383,1493,517 size=700x647 on=page
2026-12-02 09:29:15 UTC  CROP  P11 P11_c01.jpg scan_box=474,471,642,676 size=574x700 on=page
2026-12-02 09:29:15 UTC  CROP  P12 P12_c01.jpg scan_box=600,532,725,630 size=700x549
2026-12-02 09:29:15 UTC  CROP  P13 P13_c01.jpg scan_box=592,794,702,911 size=658x700
2026-12-02 09:29:15 UTC  CROP  P15 P15_c01.jpg scan_box=820,734,1561,885 size=700x143
2026-12-02 09:29:15 UTC  CROP  P16 P16_c01.jpg scan_box=1130,921,1379,1026 size=700x295
2026-12-02 09:29:16 UTC  CROP  P17 P17_c01.jpg scan_box=386,942,622,1024 size=700x243
2026-12-02 09:29:16 UTC  CROP  P19 P19_c01.jpg scan_box=616,920,817,1019 size=700x345
2026-12-02 09:29:16 UTC  CROP  P21 P21_c01.jpg scan_box=810,1144,1191,1305 size=700x296
2026-12-02 09:29:16 UTC  CROP  P22 P22_c01.jpg scan_box=68,1422,759,1589 size=700x169
2026-12-02 09:30:22 UTC  CROP  P24 P24_c01.jpg scan_box=145,1702,361,1811 size=700x353
2026-12-02 09:30:23 UTC  CROP  P26 P26_c01.jpg scan_box=199,1812,391,1971 size=700x580
2026-12-02 09:30:23 UTC  CROP  P28 P28_c01.jpg scan_box=1010,1431,1103,1531 size=651x700
2026-12-02 09:30:23 UTC  CROP  P29 P29_c01.jpg scan_box=1244,1237,1357,1329 size=700x570 on=G02
2026-12-02 09:30:23 UTC  CROP  P30 P30_c01.jpg scan_box=1148,1473,1220,1535 size=700x603
2026-12-02 09:30:23 UTC  CROP  P31 P31_c01.jpg scan_box=1241,1373,1330,1441 size=700x535
2026-12-02 09:30:23 UTC  CROP  P32 P32_c01.jpg scan_box=1147,1650,1237,1737 size=700x677
2026-12-02 09:30:23 UTC  CROP  P33 P33_c01.jpg scan_box=1350,1538,1463,1623 size=700x527
2026-12-02 09:30:24 UTC  CROP  P34 P34_c01.jpg scan_box=1204,1707,1335,1810 size=700x550
2026-12-02 09:30:24 UTC  CROP  P35 P35_c01.jpg scan_box=1212,1836,1319,1906 size=700x458
2026-12-02 09:30:24 UTC  CROP  P36 P36_c01.jpg scan_box=1333,1685,1450,1772 size=700x521
2026-12-02 09:30:24 UTC  CROP  P37 P37_c01.jpg scan_box=1522,1723,1658,1811 size=700x453
2026-12-02 09:30:24 UTC  CROP  P38 P38_c01.jpg scan_box=1432,1860,1536,1948 size=700x592
2026-12-02 09:30:24 UTC  CROP  P39 P39_c01.jpg scan_box=315,1980,836,2075 size=700x128
2026-12-02 09:30:25 UTC  CROP  P40 P40_c01.jpg scan_box=323,2068,847,2150 size=700x110
2026-12-02 09:31:46 UTC  READINGS  places=32 letters=63 seen_sha256=b5de8cae3547dcda2b13de76ae1bf59d0293f3c226e95b13c48a539f37794010
2026-12-02 09:33:38 UTC  CROP  P09 P09_c02.jpg scan_box=1363,391,1481,509 size=700x700 on=page
2026-12-02 09:33:38 UTC  CROP  P10 P10_c02.jpg scan_box=778,456,919,551 size=700x472 on=page
2026-12-02 09:33:38 UTC  CROP  P15 P15_c02.jpg scan_box=814,740,1021,883 size=700x484
2026-12-02 09:33:38 UTC  CROP  P16 P16_c02.jpg scan_box=1458,737,1560,862 size=571x700
2026-12-02 09:36:10 UTC  APPLY  places=32 changed=12 page_sha256=6ac568024b73d370ad1808c73efedb8be94bb3497da6144b34fd4f6ceabf0759 answers_sha256=d56c3626fad93b9546136bce6ce14facaf2bbaff9639f2393e733d67a0b815b3 unknown_commands=0
2026-12-02 09:36:10 UTC  DONE  all conditions hold
2026-12-02 09:51:52 UTC  DONE  all conditions hold
```
