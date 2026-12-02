# How the run worked: Q33_02_33_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_02_33_050

Page: cote 33, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 14 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 14 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:48 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=32
2026-12-02 11:36:46 UTC  CROP  P01 P01_c01.jpg scan_box=204,50,330,134 size=700x467
2026-12-02 11:36:46 UTC  CROP  P02 P02_c01.jpg scan_box=364,50,694,151 size=700x214
2026-12-02 11:36:46 UTC  CROP  P06 P06_c01.jpg scan_box=784,435,1014,533 size=700x298
2026-12-02 11:36:47 UTC  CROP  P08 P08_c01.jpg scan_box=245,648,468,736 size=700x276
2026-12-02 11:36:47 UTC  CROP  P09 P09_c01.jpg scan_box=1343,634,1646,733 size=700x229
2026-12-02 11:36:47 UTC  CROP  P10 P10_c01.jpg scan_box=443,825,734,917 size=700x221
2026-12-02 11:36:47 UTC  CROP  P11 P11_c01.jpg scan_box=927,930,1066,1000 size=700x353
2026-12-02 11:36:47 UTC  CROP  P13 P13_c01.jpg scan_box=658,1012,985,1120 size=700x231
2026-12-02 11:36:48 UTC  CROP  P15 P15_c01.jpg scan_box=1170,1113,1384,1190 size=700x252
2026-12-02 11:36:48 UTC  CROP  P17 P17_c01.jpg scan_box=820,1283,1078,1380 size=700x263
2026-12-02 11:36:48 UTC  CROP  P18 P18_c01.jpg scan_box=264,1400,362,1486 size=700x614
2026-12-02 11:36:48 UTC  CROP  P19 P19_c01.jpg scan_box=1459,1360,1682,1455 size=700x298
2026-12-02 11:36:48 UTC  CROP  P20 P20_c01.jpg scan_box=919,1565,1377,1648 size=700x127
2026-12-02 11:36:48 UTC  CROP  P22 P22_c01.jpg scan_box=724,1857,1036,1948 size=700x204
2026-12-02 11:36:49 UTC  CROP  P23 P23_c01.jpg scan_box=1382,1828,1588,1913 size=700x289
2026-12-02 11:36:49 UTC  CROP  P24 P24_c01.jpg scan_box=527,1967,987,2050 size=700x126
2026-12-02 11:36:49 UTC  CROP  P25 P25_c01.jpg scan_box=1415,1943,1614,2010 size=700x236
2026-12-02 11:36:49 UTC  CROP  P26 P26_c01.jpg scan_box=846,2049,1044,2112 size=700x223
2026-12-02 11:36:50 UTC  CROP  P27 P27_c01.jpg scan_box=1238,2040,1475,2115 size=700x222
2026-12-02 11:36:50 UTC  CROP  P28 P28_c01.jpg scan_box=516,2119,692,2192 size=700x290
2026-12-02 11:36:50 UTC  CROP  P29 P29_c01.jpg scan_box=848,2117,998,2186 size=700x322
2026-12-02 11:36:50 UTC  CROP  P32 P32_c01.jpg scan_box=1379,2104,1555,2197 size=700x370
2026-12-02 11:36:50 UTC  CROP  P33 P33_c01.jpg scan_box=18,167,267,339 size=700x484 on=G01
2026-12-02 11:36:51 UTC  CROP  P34 P34_c01.jpg scan_box=21,223,274,411 size=700x520 on=G01
2026-12-02 11:38:42 UTC  CROP  P10 P10_c02.jpg scan_box=738,818,1065,898 size=700x171
2026-12-02 11:38:42 UTC  CROP  P13 P13_c02.jpg scan_box=800,1010,883,1112 size=570x700
2026-12-02 11:38:42 UTC  CROP  P24 P24_c02.jpg scan_box=889,1951,1255,2016 size=700x124
2026-12-02 11:39:20 UTC  READINGS  places=26 letters=47 seen_sha256=f45531d793ab93acab9576232fcac50f25a7ccd739c4a20567af8d8f82552584
2026-12-02 11:39:38 UTC  CROP  P33 P33_c02.jpg scan_box=24,163,200,268 size=700x418 on=G01
2026-12-02 11:39:38 UTC  CROP  X01 X01_c01.jpg scan_box=550,1569,873,1665 size=700x208 on=G04
2026-12-02 11:42:02 UTC  APPLY  places=26 changed=19 page_sha256=fb80703da34d43fd4ccc45686b999f1ec8e7daf9e27238e378ad71302e8897d8 answers_sha256=ee045a655ea6c35769ab37ca9f11728c57227a76a4057085f270a961f1a3efd6 unknown_commands=0
2026-12-02 11:42:03 UTC  DONE  all conditions hold
2026-12-02 12:08:45 UTC  DONE  all conditions hold
```
