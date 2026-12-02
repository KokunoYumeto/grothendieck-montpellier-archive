# How the run worked: Q69_14_69_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_14_69_118

Page: cote 69, scan 118. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:10 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=11
2026-12-02 12:19:38 UTC  CROP  P01 P01_c01.jpg scan_box=106,302,383,669 size=528x700
2026-12-02 12:19:39 UTC  CROP  P01 P01_c02.jpg scan_box=277,24,740,315 size=700x440
2026-12-02 12:19:39 UTC  CROP  P02 P02_c01.jpg scan_box=997,38,1465,261 size=700x334 on=G01
2026-12-02 12:19:39 UTC  CROP  P03 P03_c01.jpg scan_box=1397,333,1546,405 size=700x338 on=G01
2026-12-02 12:19:39 UTC  CROP  P04 P04_c01.jpg scan_box=1026,535,1387,739 size=700x396 on=G01
2026-12-02 12:19:39 UTC  CROP  P05 P05_c01.jpg scan_box=485,914,851,1067 size=700x293
2026-12-02 12:19:40 UTC  CROP  P05 P05_c02.jpg scan_box=928,764,1476,858 size=700x120
2026-12-02 12:19:40 UTC  CROP  P06 P06_c01.jpg scan_box=218,1153,376,1220 size=700x297
2026-12-02 12:19:40 UTC  CROP  P06 P06_c02.jpg scan_box=1051,1040,1303,1186 size=700x406 on=G02
2026-12-02 12:19:40 UTC  CROP  P07 P07_c01.jpg scan_box=27,1458,276,1739 size=620x700 on=page.jpg
2026-12-02 12:19:41 UTC  CROP  P07 P07_c02.jpg scan_box=335,1494,572,1755 size=636x700 on=page.jpg
2026-12-02 12:19:41 UTC  CROP  P08 P08_c01.jpg scan_box=350,1842,467,2123 size=291x700
2026-12-02 12:19:41 UTC  CROP  P09 P09_c01.jpg scan_box=1534,1388,1615,1684 size=192x700 on=M01
2026-12-02 12:19:41 UTC  CROP  P09 P09_c02.jpg scan_box=1344,1392,1514,1726 size=356x700 on=M01
2026-12-02 12:19:42 UTC  CROP  P13 P13_c01.jpg scan_box=931,2250,1090,2333 size=700x365
2026-12-02 12:19:42 UTC  CROP  P13 P13_c02.jpg scan_box=506,2169,792,2318 size=700x365
2026-12-02 12:19:42 UTC  CROP  P14 P14_c01.jpg scan_box=586,1805,1039,2030 size=700x348 on=G04
2026-12-02 12:19:42 UTC  CROP  P15 P15_c01.jpg scan_box=1551,503,1655,819 size=230x700 on=page.jpg
2026-12-02 12:19:42 UTC  CROP  P16 P16_c01.jpg scan_box=1463,843,1647,1271 size=301x700 on=page.jpg
2026-12-02 12:22:06 UTC  CROP  P01 P01_c03.jpg scan_box=511,308,864,708 size=618x700
2026-12-02 12:22:06 UTC  CROP  P10 P10_c01.jpg scan_box=932,1551,1086,1747 size=550x700 on=M01
2026-12-02 12:22:06 UTC  CROP  P11 P11_c01.jpg scan_box=947,1644,1054,1748 size=700x680 on=M01
2026-12-02 12:22:06 UTC  CROP  P12 P12_c01.jpg scan_box=1015,1588,1076,1744 size=274x700 on=M01
2026-12-02 12:23:43 UTC  READINGS  places=16 letters=30 seen_sha256=a495f1a1c2602f5d20dd4d713e6408e03660caefc7999256e9296c413ce239fc
2026-12-02 12:26:07 UTC  CROP  P09 P09_c03.jpg scan_box=1343,1558,1567,2034 size=329x700 on=page.jpg
2026-12-02 12:26:07 UTC  CROP  P14 P14_c02.jpg scan_box=342,1885,486,2029 size=700x700 on=G04
2026-12-02 12:30:34 UTC  APPLY  places=16 changed=9 page_sha256=192e47b42a44f663e879cc1d3ba156bef8cdcd818f02a47ee565a02a2e317320 answers_sha256=077271cefff1ef2ed737a7ad837bad6582f929405f6b213fd0c818397e85d027 unknown_commands=0
2026-12-02 12:30:34 UTC  DONE  all conditions hold
2026-12-02 12:57:50 UTC  APPLY  places=16 changed=9 page_sha256=192e47b42a44f663e879cc1d3ba156bef8cdcd818f02a47ee565a02a2e317320 answers_sha256=480c39de16cf318fbc2e948e2bb6d9e46d0a70304b650d67fce89a70bfadc9e5 unknown_commands=0
2026-12-02 12:57:51 UTC  DONE  all conditions hold
2026-12-02 12:58:28 UTC  DONE  all conditions hold
```
