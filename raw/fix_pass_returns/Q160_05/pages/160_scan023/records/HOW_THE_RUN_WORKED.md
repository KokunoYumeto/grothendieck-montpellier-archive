# How the run worked: Q160_05_160_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_05_160_023

Page: cote 160, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:20:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:48:46 UTC  PLACES  places=21 pictures=8 his=0 placed_by_map=23
2026-12-02 08:53:54 UTC  CROP  P01 P01_c01.jpg scan_box=1050,61,1139,136 size=700x590
2026-12-02 08:53:54 UTC  CROP  P02 P02_c01.jpg scan_box=1168,17,1279,62 size=700x284
2026-12-02 08:53:54 UTC  CROP  P03 P03_c01.jpg scan_box=1037,128,1091,197 size=548x700
2026-12-02 08:53:55 UTC  CROP  P04 P04_c01.jpg scan_box=1378,119,1450,203 size=600x700
2026-12-02 08:53:55 UTC  CROP  P04 P04_c02.jpg scan_box=1120,200,1205,254 size=700x445
2026-12-02 08:53:55 UTC  CROP  P06 P06_c01.jpg scan_box=554,308,838,465 size=700x387
2026-12-02 08:53:55 UTC  CROP  P07 P07_c01.jpg scan_box=258,489,366,573 size=700x544
2026-12-02 08:53:55 UTC  CROP  P08 P08_c01.jpg scan_box=239,580,502,726 size=700x389 on=G02
2026-12-02 08:53:55 UTC  CROP  P09 P09_c01.jpg scan_box=995,513,1083,713 size=308x700 on=G02
2026-12-02 08:53:55 UTC  CROP  P10 P10_c01.jpg scan_box=1131,724,1414,811 size=700x215
2026-12-02 08:53:56 UTC  CROP  P11 P11_c01.jpg scan_box=861,2211,1388,2340 size=700x171 on=G08
2026-12-02 08:53:56 UTC  CROP  P11 P11_c02.jpg scan_box=226,2012,653,2145 size=700x218 on=G08
2026-12-02 08:53:56 UTC  CROP  P11 P11_c03.jpg scan_box=412,1838,750,2020 size=700x377 on=G08
2026-12-02 08:53:56 UTC  CROP  P12 P12_c01.jpg scan_box=1114,1631,1589,1891 size=700x383 on=G07
2026-12-02 08:53:56 UTC  CROP  P15 P15_c01.jpg scan_box=510,1440,863,1648 size=700x412 on=G06
2026-12-02 08:53:56 UTC  CROP  P16 P16_c01.jpg scan_box=1327,1323,1456,1432 size=700x591
2026-12-02 08:53:57 UTC  CROP  P17 P17_c01.jpg scan_box=437,1351,767,1426 size=700x159
2026-12-02 08:53:57 UTC  CROP  P18 P18_c01.jpg scan_box=234,1331,317,1427 size=605x700
2026-12-02 08:53:57 UTC  CROP  P19 P19_c01.jpg scan_box=1230,1205,1619,1312 size=700x193 on=G05
2026-12-02 08:53:57 UTC  CROP  P19 P19_c02.jpg scan_box=908,1215,1044,1307 size=700x474 on=G05
2026-12-02 08:53:57 UTC  CROP  P20 P20_c01.jpg scan_box=633,1093,898,1232 size=700x367 on=G05
2026-12-02 08:53:57 UTC  CROP  P21 P21_c01.jpg scan_box=1253,1055,1383,1163 size=700x582 on=G05
2026-12-02 08:53:57 UTC  CROP  P22 P22_c01.jpg scan_box=616,981,935,1137 size=700x342 on=G04
2026-12-02 08:53:58 UTC  CROP  P22 P22_c02.jpg scan_box=302,922,645,1133 size=700x431 on=G04
2026-12-02 08:53:58 UTC  CROP  P23 P23_c01.jpg scan_box=492,854,766,946 size=700x235 on=G04
2026-12-02 08:53:58 UTC  CROP  P23 P23_c02.jpg scan_box=80,748,455,942 size=700x362 on=G04
2026-12-02 08:53:58 UTC  CROP  P24 P24_c01.jpg scan_box=20,1256,271,1567 size=565x700 on=G05
2026-12-02 08:59:25 UTC  READINGS  places=21 letters=41 seen_sha256=bf2e742802ab1e933432a56fe13ca5cd20c6224f4ac4c40a716697860a254581
2026-12-02 09:02:14 UTC  CROP  P06 P06_c02.jpg scan_box=225,198,459,459 size=628x700
2026-12-02 09:02:14 UTC  CROP  P11 P11_c04.jpg scan_box=997,2225,1122,2330 size=700x588 on=G08
2026-12-02 09:02:14 UTC  CROP  P11 P11_c05.jpg scan_box=1049,2027,1443,2131 size=700x185 on=G08
2026-12-02 09:02:14 UTC  CROP  P21 P21_c02.jpg scan_box=1279,975,1533,1086 size=700x306 on=G04
2026-12-02 09:18:00 UTC  APPLY  places=21 changed=9 page_sha256=1cc60a2d06b0764350e701a49c49055348f37f6c74b5bb769be8dfa805cbcee3 answers_sha256=0c57a7f8c8866df945bec5efbd1171b1fa4d3e553f25c6e3270f797bb7f8decd unknown_commands=0
2026-12-02 09:18:00 UTC  DONE  all conditions hold
2026-12-02 09:20:06 UTC  DONE  all conditions hold
```
