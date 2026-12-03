# How the run worked: Q46_09_46_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_09_46_003

Page: cote 46, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 14:56:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 11 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| PLAIN | 4 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 5 |
| kept, without a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:51:33 UTC  PLACES  places=31 pictures=3 his=0 placed_by_map=18
2026-12-03 14:52:36 UTC  CROP  P01 P01_c01.jpg scan_box=963,196,1586,317 size=700x136
2026-12-03 14:52:37 UTC  CROP  P04 P04_c01.jpg scan_box=869,445,1045,504 size=700x235
2026-12-03 14:52:37 UTC  CROP  P08 P08_c01.jpg scan_box=1143,594,1305,641 size=700x203 on=G01
2026-12-03 14:52:37 UTC  CROP  P10 P10_c01.jpg scan_box=1029,628,1079,666 size=700x532 on=G01
2026-12-03 14:52:37 UTC  CROP  P13 P13_c01.jpg scan_box=1600,710,1768,786 size=700x317
2026-12-03 14:52:37 UTC  CROP  P15 P15_c01.jpg scan_box=1229,790,1748,842 size=700x70 on=G02
2026-12-03 14:52:38 UTC  CROP  P16 P16_c01.jpg scan_box=447,837,839,895 size=700x104 on=G02
2026-12-03 14:52:38 UTC  CROP  P17 P17_c01.jpg scan_box=448,898,932,957 size=700x85 on=G02
2026-12-03 14:52:38 UTC  CROP  P20 P20_c01.jpg scan_box=470,1032,522,1083 size=700x687
2026-12-03 14:52:38 UTC  CROP  P21 P21_c01.jpg scan_box=600,1078,927,1155 size=700x165
2026-12-03 14:52:38 UTC  CROP  P22 P22_c01.jpg scan_box=912,1071,1281,1141 size=700x133
2026-12-03 14:52:39 UTC  CROP  P24 P24_c01.jpg scan_box=601,1166,1097,1226 size=700x85
2026-12-03 14:52:39 UTC  CROP  P25 P25_c01.jpg scan_box=1123,1162,1272,1218 size=700x263
2026-12-03 14:52:39 UTC  CROP  P28 P28_c01.jpg scan_box=304,988,457,1154 size=645x700
2026-12-03 14:52:39 UTC  CROP  P29 P29_c01.jpg scan_box=1373,943,1631,1018 size=700x203
2026-12-03 14:52:39 UTC  CROP  P30 P30_c01.jpg scan_box=350,1031,584,1278 size=663x700
2026-12-03 14:52:39 UTC  CROP  P31 P31_c01.jpg scan_box=605,1300,1046,1381 size=700x129
2026-12-03 14:52:40 UTC  CROP  P32 P32_c01.jpg scan_box=1301,620,1769,699 size=700x118 on=G01
2026-12-03 14:52:40 UTC  CROP  P33 P33_c01.jpg scan_box=1022,824,1428,897 size=700x126 on=G02
2026-12-03 14:52:40 UTC  CROP  P34 P34_c01.jpg scan_box=186,957,428,1082 size=700x362 on=page.jpg
2026-12-03 14:53:48 UTC  READINGS  places=31 letters=61 seen_sha256=721db453ee9faf08ed6f9aab6d02de028784794520ae105fb8daff26b2d07000
2026-12-03 14:54:55 UTC  CROP  P28 P28_c02.jpg scan_box=457,1294,579,1361 size=700x384
2026-12-03 14:54:55 UTC  CROP  P29 P29_c02.jpg scan_box=182,961,439,1086 size=700x340 on=page.jpg
2026-12-03 14:54:56 UTC  CROP  P30 P30_c02.jpg scan_box=1315,945,1627,1014 size=700x155
2026-12-03 14:54:56 UTC  CROP  P31 P31_c02.jpg scan_box=19,256,155,436 size=529x700 on=page.jpg
2026-12-03 14:54:56 UTC  CROP  P33 P33_c02.jpg scan_box=1094,838,1540,895 size=700x89 on=G02
2026-12-03 14:56:46 UTC  APPLY  places=31 changed=14 page_sha256=d8ee88103f9e644755ef1064a77d64b1f0f9a384420d5b3222555f0c1fd72827 answers_sha256=a587a1d5dee22412c4bb7f198a882c4a1a4b9d0d55e8bee1cd1b38c1f58a14f4 unknown_commands=0
2026-12-03 14:56:46 UTC  DONE  all conditions hold
```
