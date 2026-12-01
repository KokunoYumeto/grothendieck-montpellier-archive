# How the run worked: FIXA34_79_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA34_79_047

Page: cote 79, scan 47. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:35 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=16
2026-12-01 15:12:54 UTC  CROP  P01 P01_c01.jpg scan_box=1434,73,1530,171 size=686x700
2026-12-01 15:12:54 UTC  CROP  P02 P02_c01.jpg scan_box=541,146,815,226 size=700x204
2026-12-01 15:12:54 UTC  CROP  P04 P04_c01.jpg scan_box=653,680,1083,771 size=700x148
2026-12-01 15:12:54 UTC  CROP  P05 P05_c01.jpg scan_box=487,773,786,897 size=700x290
2026-12-01 15:12:54 UTC  CROP  P05 P05_c02.jpg scan_box=833,772,1098,891 size=700x314
2026-12-01 15:12:54 UTC  CROP  P05 P05_c03.jpg scan_box=1076,800,1248,895 size=700x387
2026-12-01 15:12:54 UTC  CROP  P06 P06_c01.jpg scan_box=651,891,995,1004 size=700x230
2026-12-01 15:12:54 UTC  CROP  P06 P06_c02.jpg scan_box=986,897,1217,1006 size=700x330
2026-12-01 15:12:54 UTC  CROP  P08 P08_c01.jpg scan_box=887,1158,1018,1221 size=700x337
2026-12-01 15:12:54 UTC  CROP  P09 P09_c01.jpg scan_box=476,1228,658,1358 size=700x500
2026-12-01 15:12:54 UTC  CROP  P09 P09_c02.jpg scan_box=838,1211,1128,1348 size=700x331
2026-12-01 15:12:54 UTC  CROP  P09 P09_c03.jpg scan_box=1129,1200,1435,1354 size=700x352
2026-12-01 15:12:55 UTC  CROP  P09 P09_c04.jpg scan_box=1390,1171,1567,1331 size=700x633
2026-12-01 15:12:55 UTC  CROP  P10 P10_c01.jpg scan_box=1046,1349,1219,1445 size=700x388
2026-12-01 15:12:55 UTC  CROP  P11 P11_c01.jpg scan_box=1400,1337,1529,1425 size=700x478
2026-12-01 15:12:55 UTC  CROP  P12 P12_c01.jpg scan_box=958,1430,1115,1522 size=700x410
2026-12-01 15:12:55 UTC  CROP  P13 P13_c01.jpg scan_box=835,1565,920,1650 size=700x700
2026-12-01 15:12:55 UTC  CROP  P14 P14_c01.jpg scan_box=1288,1497,1417,1587 size=700x488
2026-12-01 15:12:55 UTC  CROP  P15 P15_c01.jpg scan_box=411,1669,534,1759 size=700x512
2026-12-01 15:12:55 UTC  CROP  P18 P18_c01.jpg scan_box=931,1702,1504,1803 size=700x123
2026-12-01 15:12:55 UTC  CROP  P19 P19_c01.jpg scan_box=684,1817,953,1926 size=700x284
2026-12-01 15:12:55 UTC  CROP  P20 P20_c01.jpg scan_box=700,2011,953,2110 size=700x274
2026-12-01 15:12:56 UTC  CROP  P20 P20_c02.jpg scan_box=994,2014,1216,2118 size=700x328
2026-12-01 15:13:27 UTC  READINGS  places=16 letters=24 seen_sha256=019a9ad7d02b755add338e5fe5c8efa26fe3240da58c8a0ced496e9a0a76adae
2026-12-01 15:13:43 UTC  CROP  P02 P02_c02.jpg scan_box=535,147,1078,224 size=700x99
2026-12-01 15:13:43 UTC  CROP  P01 P01_c02.jpg scan_box=1467,69,1516,173 size=330x700
2026-12-01 15:13:43 UTC  CROP  P09 P09_c05.jpg scan_box=505,1241,571,1296 size=700x583
2026-12-01 15:13:43 UTC  CROP  P09 P09_c06.jpg scan_box=1196,1260,1326,1355 size=700x512
2026-12-01 15:13:43 UTC  CROP  P05 P05_c04.jpg scan_box=1181,844,1224,888 size=684x700
2026-12-01 15:13:43 UTC  CROP  P08 P08_c02.jpg scan_box=881,1150,1041,1229 size=700x346
2026-12-01 15:14:06 UTC  CROP  P02 P02_c03.jpg scan_box=622,148,754,203 size=700x292
2026-12-01 15:14:06 UTC  CROP  P02 P02_c04.jpg scan_box=629,157,696,200 size=700x449
2026-12-01 15:14:06 UTC  CROP  P01 P01_c03.jpg scan_box=1334,68,1524,176 size=700x398
2026-12-01 15:14:51 UTC  APPLY  places=16 changed=4 page_sha256=fc85f4a6e8835a6829bc824fd376033bef3fa220a8f627ad65469b974665a0f1 answers_sha256=5954cff6e9f54d7bb7559e00aa30cc0f38fb14401d0081ecd5b6c096b0f61139 unknown_commands=0
2026-12-01 15:14:52 UTC  DONE  all conditions hold
2026-12-01 15:44:14 UTC  DONE  all conditions hold
```
