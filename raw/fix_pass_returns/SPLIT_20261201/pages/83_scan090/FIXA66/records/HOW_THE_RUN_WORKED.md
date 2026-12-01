# How the run worked: FIXA66_83_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA66_83_090

Page: cote 83, scan 90. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:02 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=20
2026-12-01 15:09:32 UTC  CROP  P01 P01_c01.jpg scan_box=289,155,388,255 size=693x700
2026-12-01 15:09:32 UTC  CROP  P01 P01_c02.jpg scan_box=609,95,868,195 size=700x270
2026-12-01 15:09:32 UTC  CROP  P01 P01_c03.jpg scan_box=619,222,840,301 size=700x250
2026-12-01 15:09:32 UTC  CROP  P01 P01_c04.jpg scan_box=864,225,1172,300 size=700x170
2026-12-01 15:09:32 UTC  CROP  P01 P01_c05.jpg scan_box=645,325,1092,407 size=700x128
2026-12-01 15:09:32 UTC  CROP  P01 P01_c06.jpg scan_box=649,440,889,527 size=700x254
2026-12-01 15:09:32 UTC  CROP  P01 P01_c07.jpg scan_box=888,434,1229,525 size=700x187
2026-12-01 15:09:32 UTC  CROP  P01 P01_c08.jpg scan_box=1359,129,1668,254 size=700x283
2026-12-01 15:09:32 UTC  CROP  P01 P01_c09.jpg scan_box=756,537,1205,617 size=700x125
2026-12-01 15:09:32 UTC  CROP  P01 P01_c10.jpg scan_box=55,167,315,531 size=500x700 on=page.jpg
2026-12-01 15:09:33 UTC  CROP  P02 P02_c01.jpg scan_box=247,566,315,678 size=425x700 on=page.jpg
2026-12-01 15:09:33 UTC  CROP  P03 P03_c01.jpg scan_box=285,787,579,903 size=700x276
2026-12-01 15:09:33 UTC  CROP  P04 P04_c01.jpg scan_box=296,905,730,989 size=700x135
2026-12-01 15:09:33 UTC  CROP  P05 P05_c01.jpg scan_box=501,1010,931,1085 size=700x122
2026-12-01 15:09:33 UTC  CROP  P05 P05_c02.jpg scan_box=932,983,1220,1062 size=700x192
2026-12-01 15:09:33 UTC  CROP  P05 P05_c03.jpg scan_box=1201,959,1527,1041 size=700x176
2026-12-01 15:09:33 UTC  CROP  P06 P06_c01.jpg scan_box=1117,1039,1550,1129 size=700x145
2026-12-01 15:09:33 UTC  CROP  P07 P07_c01.jpg scan_box=1164,1160,1343,1250 size=700x352
2026-12-01 15:09:33 UTC  CROP  P08 P08_c01.jpg scan_box=284,1303,596,1400 size=700x218
2026-12-01 15:09:33 UTC  CROP  P09 P09_c01.jpg scan_box=450,1324,915,1458 size=700x202
2026-12-01 15:09:34 UTC  CROP  P09 P09_c02.jpg scan_box=904,1274,1383,1404 size=700x190
2026-12-01 15:09:34 UTC  CROP  P09 P09_c03.jpg scan_box=1366,1260,1664,1368 size=700x254
2026-12-01 15:09:34 UTC  CROP  P11 P11_c01.jpg scan_box=943,1481,1017,1556 size=691x700
2026-12-01 15:09:34 UTC  CROP  P13 P13_c01.jpg scan_box=356,1868,480,1962 size=700x531
2026-12-01 15:09:34 UTC  CROP  P14 P14_c01.jpg scan_box=868,1856,939,1935 size=629x700
2026-12-01 15:09:34 UTC  CROP  P15 P15_c01.jpg scan_box=464,1946,584,2027 size=700x472
2026-12-01 15:09:34 UTC  CROP  P16 P16_c01.jpg scan_box=873,1948,950,2023 size=700x682
2026-12-01 15:09:35 UTC  CROP  P17 P17_c01.jpg scan_box=947,1935,1086,2000 size=700x327
2026-12-01 15:09:35 UTC  CROP  P19 P19_c01.jpg scan_box=718,2155,911,2223 size=700x247
2026-12-01 15:09:35 UTC  CROP  P20 P20_c01.jpg scan_box=1203,2186,1309,2266 size=700x528
2026-12-01 15:09:35 UTC  CROP  P21 P21_c01.jpg scan_box=38,1897,290,2271 size=472x700 on=G04
2026-12-01 15:09:35 UTC  CROP  P21 P21_c02.jpg scan_box=193,1794,435,2024 size=700x665 on=G04
2026-12-01 15:10:00 UTC  CROP  P12 P12_c01.jpg scan_box=1039,1709,1231,1786 size=700x281
2026-12-01 15:10:00 UTC  CROP  P10 P10_c01.jpg scan_box=554,1389,730,1479 size=700x358
2026-12-01 15:10:00 UTC  CROP  P18 P18_c01.jpg scan_box=597,2129,726,2188 size=700x320
2026-12-01 15:10:00 UTC  CROP  P21 P21_c03.jpg scan_box=29,2154,254,2341 size=700x582 on=G04
2026-12-01 15:10:00 UTC  CROP  P01 P01_c11.jpg scan_box=1025,229,1143,283 size=700x320
2026-12-01 15:10:00 UTC  CROP  P01 P01_c12.jpg scan_box=660,124,750,188 size=700x498
2026-12-01 15:10:00 UTC  CROP  P01 P01_c13.jpg scan_box=776,124,859,189 size=700x548
2026-12-01 15:10:00 UTC  CROP  P17 P17_c02.jpg scan_box=1117,1927,1201,1992 size=700x542
2026-12-01 15:10:00 UTC  CROP  P09 P09_c04.jpg scan_box=454,1332,566,1417 size=700x531
2026-12-01 15:10:01 UTC  CROP  P07 P07_c02.jpg scan_box=1195,1142,1343,1239 size=700x459
2026-12-01 15:10:31 UTC  READINGS  places=21 letters=32 seen_sha256=850942c93afa173185d99bb63d33c253a3455fde206e1c7a6aac6a13f5f319b3
2026-12-01 15:11:04 UTC  CROP  P09 P09_c05.jpg scan_box=1078,1306,1619,1371 size=700x84
2026-12-01 15:11:04 UTC  CROP  P17 P17_c03.jpg scan_box=904,1924,1235,2016 size=700x195
2026-12-01 15:11:04 UTC  CROP  P21 P21_c04.jpg scan_box=39,1931,200,2053 size=700x530 on=G04
2026-12-01 15:12:58 UTC  APPLY  places=21 changed=5 page_sha256=464f2cadecf71eeae169667eaa3217c21767c315c0329242128325eafb702e2a answers_sha256=6ff0d74e1869c33792a8173a5d19b23d7e5d42e17f4755da507ab75b634a936f unknown_commands=0
2026-12-01 15:13:01 UTC  DONE  all conditions hold
2026-12-01 15:43:53 UTC  DONE  all conditions hold
```
