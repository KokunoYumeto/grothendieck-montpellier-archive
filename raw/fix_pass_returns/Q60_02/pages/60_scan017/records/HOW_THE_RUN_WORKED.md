# How the run worked: Q60_02_60_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_02_60_017

Page: cote 60, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:53 UTC  PLACES  places=22 pictures=3 his=0 placed_by_map=27
2026-12-02 11:34:32 UTC  CROP  P01 P01_c01.jpg scan_box=420,121,559,206 size=700x428
2026-12-02 11:34:32 UTC  CROP  P02 P02_c01.jpg scan_box=1339,107,1600,260 size=700x410
2026-12-02 11:34:32 UTC  CROP  P03 P03_c01.jpg scan_box=694,210,891,290 size=700x284
2026-12-02 11:34:32 UTC  CROP  P05 P05_c01.jpg scan_box=1093,308,1258,380 size=700x305
2026-12-02 11:34:33 UTC  CROP  P06 P06_c01.jpg scan_box=1307,393,1548,461 size=700x198
2026-12-02 11:34:33 UTC  CROP  P11 P11_c01.jpg scan_box=1137,742,1647,851 size=700x150
2026-12-02 11:34:33 UTC  CROP  P12 P12_c01.jpg scan_box=409,913,466,976 size=633x700
2026-12-02 11:34:33 UTC  CROP  P13 P13_c01.jpg scan_box=487,912,580,974 size=700x467
2026-12-02 11:34:33 UTC  CROP  P14 P14_c01.jpg scan_box=720,848,1589,948 size=700x81
2026-12-02 11:34:33 UTC  CROP  P16 P16_c01.jpg scan_box=561,1046,1403,1155 size=700x91
2026-12-02 11:34:34 UTC  CROP  P17 P17_c01.jpg scan_box=550,1193,883,1284 size=700x191
2026-12-02 11:34:34 UTC  CROP  P18 P18_c01.jpg scan_box=512,1522,726,1598 size=700x249
2026-12-02 11:34:34 UTC  CROP  P19 P19_c01.jpg scan_box=791,1491,908,1582 size=700x544
2026-12-02 11:34:34 UTC  CROP  P20 P20_c01.jpg scan_box=928,1513,1143,1597 size=700x273
2026-12-02 11:34:34 UTC  CROP  P28 P28_c01.jpg scan_box=30,2047,123,2124 size=700x580
2026-12-02 11:35:10 UTC  CROP  P02 P02_c02.jpg scan_box=1121,125,1358,182 size=700x168
2026-12-02 11:35:10 UTC  CROP  P16 P16_c02.jpg scan_box=787,1063,935,1129 size=700x312
2026-12-02 11:35:11 UTC  CROP  P16 P16_c03.jpg scan_box=1294,1040,1391,1108 size=700x491
2026-12-02 11:35:11 UTC  CROP  P08 P08_c01.jpg scan_box=271,592,431,682 size=700x394
2026-12-02 11:35:11 UTC  CROP  P23 P23_c01.jpg scan_box=435,1882,567,1969 size=700x461
2026-12-02 11:35:11 UTC  CROP  P10 P10_c01.jpg scan_box=909,808,1129,870 size=700x197
2026-12-02 11:35:11 UTC  CROP  P04 P04_c01.jpg scan_box=628,323,941,391 size=700x152
2026-12-02 11:35:11 UTC  CROP  P25 P25_c01.jpg scan_box=670,1954,779,2037 size=700x533
2026-12-02 11:35:57 UTC  READINGS  places=22 letters=39 seen_sha256=5b11f1f474425b10d0f13b7352521d9b031d0088866331ca47d509c1e11fd196
2026-12-02 11:36:47 UTC  CROP  P28 P28_c02.jpg scan_box=1160,744,1614,805 size=700x94 on=G02
2026-12-02 11:42:55 UTC  CROP  P15 P15_c01.jpg scan_box=1398,949,1595,1036 size=700x309
2026-12-02 11:42:55 UTC  CROP  P02 P02_c03.jpg scan_box=1354,117,1461,179 size=700x406
2026-12-02 11:45:14 UTC  APPLY  places=22 changed=13 page_sha256=4afdd33e509fa7c6633c56574b53ed35aaf12cad758970cb290f623b0091d2a6 answers_sha256=86d0ffbca3f40c218ceb85d2779dec7dd4311bc3645a284a453144d52aaca7af unknown_commands=0
2026-12-02 11:45:14 UTC  DONE  all conditions hold
2026-12-02 12:17:10 UTC  DONE  all conditions hold
2026-12-02 12:17:35 UTC  DONE  all conditions hold
```
