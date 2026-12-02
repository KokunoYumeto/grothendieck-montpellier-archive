# How the run worked: Q156x4s_07_156-4_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_07_156-4_061

Page: cote 156-4, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:47 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=24
2026-12-02 15:47:31 UTC  CROP  X01 X01_c01.jpg scan_box=318,176,532,263 size=700x285 on=G01
2026-12-02 15:47:31 UTC  CROP  P01 P01_c01.jpg scan_box=922,174,1283,282 size=700x209
2026-12-02 15:47:31 UTC  CROP  P02 P02_c01.jpg scan_box=1484,174,1603,256 size=700x482
2026-12-02 15:47:32 UTC  CROP  P03 P03_c01.jpg scan_box=274,279,449,412 size=700x532
2026-12-02 15:47:32 UTC  CROP  P04 P04_c01.jpg scan_box=443,279,594,383 size=700x482
2026-12-02 15:47:32 UTC  CROP  P05 P05_c01.jpg scan_box=853,264,1033,388 size=700x482
2026-12-02 15:47:32 UTC  CROP  P06 P06_c01.jpg scan_box=1035,340,1254,452 size=700x358
2026-12-02 15:47:32 UTC  CROP  P07 P07_c01.jpg scan_box=1233,341,1390,465 size=700x553
2026-12-02 15:47:32 UTC  CROP  P08 P08_c01.jpg scan_box=283,608,663,741 size=700x245
2026-12-02 15:47:32 UTC  CROP  P09 P09_c01.jpg scan_box=1110,590,1326,689 size=700x321
2026-12-02 15:47:33 UTC  CROP  P10 P10_c01.jpg scan_box=215,797,644,960 size=700x266
2026-12-02 15:47:33 UTC  CROP  P13 P13_c01.jpg scan_box=1478,900,1662,1064 size=700x624 on=page.jpg
2026-12-02 15:47:33 UTC  CROP  P14 P14_c01.jpg scan_box=702,1160,1114,1310 size=700x255
2026-12-02 15:47:33 UTC  CROP  P16 P16_c01.jpg scan_box=569,1296,668,1443 size=471x700
2026-12-02 15:47:33 UTC  CROP  P17 P17_c01.jpg scan_box=270,1449,417,1545 size=700x457
2026-12-02 15:47:34 UTC  CROP  P19 P19_c01.jpg scan_box=543,1549,1105,1659 size=700x137
2026-12-02 15:47:34 UTC  CROP  P23 P23_c01.jpg scan_box=485,1672,714,1826 size=700x471
2026-12-02 15:47:34 UTC  CROP  P24 P24_c01.jpg scan_box=780,1988,923,2089 size=700x494
2026-12-02 15:47:34 UTC  CROP  P25 P25_c01.jpg scan_box=14,1011,315,1615 size=349x700 on=G03
2026-12-02 15:47:34 UTC  CROP  P26 P26_c01.jpg scan_box=22,1638,243,1911 size=567x700 on=G03
2026-12-02 15:49:04 UTC  CROP  P25 P25_c02.jpg scan_box=3,900,442,1458 size=551x700 on=page.jpg
2026-12-02 15:49:56 UTC  READINGS  places=19 letters=26 seen_sha256=455a943dba87123d83bfa15b14bf91a2b37a73a476349b3af3237126683e3567
2026-12-02 15:53:14 UTC  APPLY  places=19 changed=12 page_sha256=dbdbe364f4038f331c51a81896137849ce9749aa31ec49c6d2153750bfae1519 answers_sha256=2524ca2f536b18718100b56207213e313ecff920554be6e3c622d295a9a3e24e unknown_commands=0
2026-12-02 15:53:14 UTC  DONE  all conditions hold
```
