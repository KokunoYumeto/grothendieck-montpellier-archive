# How the run worked: Q157x3_44_157-3_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_44_157-3_221

Page: cote 157-3, scan 221. Written by tools/done.py from out/progress.log, 2026-12-03 18:52:34 UTC.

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
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:39:20 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=29
2026-12-03 18:41:46 UTC  CROP  P03 P03_c01.jpg scan_box=340,119,997,207 size=700x94
2026-12-03 18:41:46 UTC  CROP  P05 P05_c01.jpg scan_box=705,182,924,240 size=700x185
2026-12-03 18:41:46 UTC  CROP  P06 P06_c01.jpg scan_box=279,231,719,291 size=700x95
2026-12-03 18:41:46 UTC  CROP  P08 P08_c01.jpg scan_box=477,334,820,426 size=700x188
2026-12-03 18:41:46 UTC  CROP  P10 P10_c01.jpg scan_box=312,481,811,573 size=700x129
2026-12-03 18:41:47 UTC  CROP  P11 P11_c01.jpg scan_box=1002,449,1647,551 size=700x111
2026-12-03 18:41:47 UTC  CROP  P12 P12_c01.jpg scan_box=637,548,694,620 size=554x700
2026-12-03 18:41:47 UTC  CROP  P14 P14_c01.jpg scan_box=1283,505,1430,583 size=700x371
2026-12-03 18:41:47 UTC  CROP  P15 P15_c01.jpg scan_box=797,806,1322,910 size=700x139
2026-12-03 18:41:47 UTC  CROP  P19 P19_c01.jpg scan_box=482,1101,842,1281 size=700x350
2026-12-03 18:41:47 UTC  CROP  P19 P19_c02.jpg scan_box=889,1088,1433,1243 size=700x199
2026-12-03 18:41:48 UTC  CROP  P20 P20_c01.jpg scan_box=1110,1223,1383,1410 size=700x479
2026-12-03 18:41:48 UTC  CROP  P23 P23_c01.jpg scan_box=709,1461,1062,1558 size=700x192
2026-12-03 18:41:48 UTC  CROP  P23 P23_c02.jpg scan_box=1057,1455,1395,1537 size=700x170
2026-12-03 18:41:48 UTC  CROP  P25 P25_c01.jpg scan_box=754,1728,1007,1802 size=700x205
2026-12-03 18:41:48 UTC  CROP  P25 P25_c02.jpg scan_box=1000,1714,1262,1798 size=700x224
2026-12-03 18:41:49 UTC  CROP  P26 P26_c01.jpg scan_box=818,1834,1085,1929 size=700x249
2026-12-03 18:41:49 UTC  CROP  P26 P26_c02.jpg scan_box=1085,1823,1351,1922 size=700x261
2026-12-03 18:41:49 UTC  CROP  P27 P27_c01.jpg scan_box=1545,1815,1660,1901 size=700x523
2026-12-03 18:41:49 UTC  CROP  P28 P28_c01.jpg scan_box=699,1927,1103,2029 size=700x177
2026-12-03 18:41:49 UTC  CROP  P28 P28_c02.jpg scan_box=1090,1906,1424,2026 size=700x251
2026-12-03 18:41:49 UTC  CROP  P28 P28_c03.jpg scan_box=1403,1900,1670,2014 size=700x299
2026-12-03 18:41:50 UTC  CROP  P30 P30_c01.jpg scan_box=573,610,791,819 size=700x671 on=G03
2026-12-03 18:45:11 UTC  READINGS  places=17 letters=17 seen_sha256=bff80d3c85af90bfb9828ee59d4c7d247469827ef32b09aedba07989ac0ce819
2026-12-03 18:46:27 UTC  CROP  P19 P19_c03.jpg scan_box=1500,1150,1642,1227 size=700x380 on=G04
2026-12-03 18:46:28 UTC  CROP  X01 X01_c01.jpg scan_box=658,784,742,855 size=700x592 on=G03
2026-12-03 18:52:04 UTC  APPLY  places=17 changed=14 page_sha256=f018dc0167100fa963ce5e580c14b45ab519ab946d49d75e446a6bc718514946 answers_sha256=d962db7b3cc69727417fa121d5588560cd0d51e032ed03dbe8a57b4766ffd496 unknown_commands=0
2026-12-03 18:52:05 UTC  DONE  all conditions hold
2026-12-03 18:52:34 UTC  DONE  all conditions hold
```
