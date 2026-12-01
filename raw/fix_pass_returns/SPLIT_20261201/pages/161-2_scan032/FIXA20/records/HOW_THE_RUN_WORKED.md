# How the run worked: FIXA20_161-2_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA20_161-2_032

Page: cote 161-2, scan 32. Written by tools/done.py from out/progress.log, 2026-12-01 15:56:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:24:37 UTC  PLACES  places=31 pictures=4 his=0 placed_by_map=28
2026-12-01 15:24:57 UTC  CROP  P01 P01_c01.jpg scan_box=871,169,1083,234 size=700x215
2026-12-01 15:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=757,235,811,299 size=591x700
2026-12-01 15:24:57 UTC  CROP  P03 P03_c01.jpg scan_box=1199,227,1362,304 size=700x331
2026-12-01 15:24:57 UTC  CROP  P03 P03_c02.jpg scan_box=1378,252,1532,310 size=700x264
2026-12-01 15:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=277,321,338,396 size=569x700
2026-12-01 15:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=762,328,1142,381 size=700x98
2026-12-01 15:24:57 UTC  CROP  P06 P06_c01.jpg scan_box=1142,290,1345,349 size=700x203
2026-12-01 15:24:58 UTC  CROP  P07 P07_c01.jpg scan_box=1149,330,1252,382 size=700x353
2026-12-01 15:24:58 UTC  CROP  P08 P08_c01.jpg scan_box=1253,321,1400,377 size=700x267
2026-12-01 15:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=345,405,427,466 size=700x521
2026-12-01 15:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=605,377,816,459 size=700x272
2026-12-01 15:24:58 UTC  CROP  P10 P10_c02.jpg scan_box=817,373,1039,437 size=700x202
2026-12-01 15:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=1307,389,1524,461 size=700x232
2026-12-01 15:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=439,488,523,540 size=700x433
2026-12-01 15:24:58 UTC  CROP  P14 P14_c01.jpg scan_box=1354,470,1512,538 size=700x301
2026-12-01 15:24:58 UTC  CROP  P15 P15_c01.jpg scan_box=667,541,833,617 size=700x320
2026-12-01 15:24:58 UTC  CROP  P17 P17_c01.jpg scan_box=1196,614,1254,683 size=588x700
2026-12-01 15:24:58 UTC  CROP  P18 P18_c01.jpg scan_box=351,792,422,849 size=700x562
2026-12-01 15:24:58 UTC  CROP  P19 P19_c01.jpg scan_box=522,781,598,847 size=700x608
2026-12-01 15:24:58 UTC  CROP  P20 P20_c01.jpg scan_box=911,785,980,846 size=700x619
2026-12-01 15:24:58 UTC  CROP  P21 P21_c01.jpg scan_box=1270,777,1534,842 size=700x172
2026-12-01 15:24:58 UTC  CROP  P22 P22_c01.jpg scan_box=574,866,619,916 size=630x700
2026-12-01 15:24:58 UTC  CROP  P23 P23_c01.jpg scan_box=1134,857,1366,918 size=700x184
2026-12-01 15:24:58 UTC  CROP  P24 P24_c01.jpg scan_box=1540,864,1592,921 size=639x700
2026-12-01 15:24:58 UTC  CROP  P25 P25_c01.jpg scan_box=928,938,1057,1001 size=700x342
2026-12-01 15:24:58 UTC  CROP  P26 P26_c01.jpg scan_box=1205,937,1268,994 size=700x633
2026-12-01 15:24:58 UTC  CROP  P27 P27_c01.jpg scan_box=1440,943,1585,1008 size=700x314
2026-12-01 15:24:58 UTC  CROP  P28 P28_c01.jpg scan_box=525,1108,587,1160 size=700x587
2026-12-01 15:24:58 UTC  CROP  P29 P29_c01.jpg scan_box=1178,1084,1383,1151 size=700x229
2026-12-01 15:24:58 UTC  CROP  P31 P31_c01.jpg scan_box=454,1163,613,1229 size=700x291
2026-12-01 15:24:58 UTC  CROP  P32 P32_c01.jpg scan_box=70,7,444,157 size=700x281 on=page.jpg
2026-12-01 15:24:58 UTC  CROP  P33 P33_c01.jpg scan_box=51,404,326,707 size=635x700 on=page.jpg
2026-12-01 15:24:59 UTC  CROP  P34 P34_c01.jpg scan_box=47,416,310,703 size=641x700 on=G02
2026-12-01 15:24:59 UTC  CROP  P34 P34_c02.jpg scan_box=47,536,221,693 size=700x632 on=G02
2026-12-01 15:25:33 UTC  READINGS  places=31 letters=48 seen_sha256=8c979aff836088d0dbf935946854677460d1b4b283a3582677756ce27a3e8d3a
2026-12-01 15:25:46 UTC  CROP  P06 P06_c02.jpg scan_box=1241,295,1346,339 size=700x293
2026-12-01 15:25:46 UTC  CROP  P25 P25_c02.jpg scan_box=924,943,1052,994 size=700x279
2026-12-01 15:25:46 UTC  CROP  P28 P28_c02.jpg scan_box=615,1080,852,1177 size=700x286
2026-12-01 15:25:46 UTC  CROP  P29 P29_c02.jpg scan_box=870,1088,1107,1170 size=700x242
2026-12-01 15:25:46 UTC  CROP  P32 P32_c02.jpg scan_box=176,15,408,118 size=700x311 on=page.jpg
2026-12-01 15:25:46 UTC  CROP  P33 P33_c02.jpg scan_box=1339,3,1630,90 size=700x209 on=page.jpg
2026-12-01 15:25:46 UTC  CROP  P21 P21_c02.jpg scan_box=1448,780,1523,836 size=700x523
2026-12-01 15:25:46 UTC  CROP  P04 P04_c02.jpg scan_box=287,324,332,391 size=470x700
2026-12-01 15:25:46 UTC  CROP  P08 P08_c02.jpg scan_box=1253,321,1400,377 size=700x267
2026-12-01 15:27:15 UTC  APPLY  places=31 changed=8 page_sha256=b7b58cd83bd7533ea3e91914a1a8981d545964e46904a7259ac7b4eb18529ab1 answers_sha256=2220ef8a56446d502b48e0ea2df1bc5563e9669e62f112d5f6fd0cbcd09f56e7 unknown_commands=0
2026-12-01 15:27:17 UTC  DONE  all conditions hold
2026-12-01 15:56:41 UTC  DONE  all conditions hold
```
