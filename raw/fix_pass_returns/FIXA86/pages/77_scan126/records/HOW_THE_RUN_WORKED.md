# How the run worked: FIXA86_77_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_126

Page: cote 77, scan 126. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:52:17 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=0
2026-12-01 10:52:33 UTC  CROP  P03 P03_c01.jpg scan_box=1238,54,1498,150 size=700x258
2026-12-01 10:52:34 UTC  CROP  P04 P04_c01.jpg scan_box=513,115,656,162 size=700x230
2026-12-01 10:52:34 UTC  CROP  P05 P05_c01.jpg scan_box=246,255,374,313 size=700x317 on=G02
2026-12-01 10:52:34 UTC  CROP  P06 P06_c01.jpg scan_box=1370,346,1549,433 size=700x340
2026-12-01 10:52:35 UTC  CROP  P07 P07_c01.jpg scan_box=456,447,538,505 size=700x495
2026-12-01 10:52:35 UTC  CROP  P08 P08_c01.jpg scan_box=1379,530,1671,686 size=700x374 on=page.jpg
2026-12-01 10:52:36 UTC  CROP  P08 P08_c02.jpg scan_box=195,582,1440,694 size=700x63 on=page.jpg
2026-12-01 10:52:50 UTC  CROP  P09 P09_c01.jpg scan_box=808,904,1001,985 size=700x294
2026-12-01 10:52:50 UTC  CROP  P10 P10_c01.jpg scan_box=187,1037,873,1157 size=700x122 on=page.jpg
2026-12-01 10:52:51 UTC  CROP  P10 P10_c02.jpg scan_box=841,1033,1396,1153 size=700x151 on=page.jpg
2026-12-01 10:52:51 UTC  CROP  P11 P11_c01.jpg scan_box=916,1377,1002,1443 size=700x537
2026-12-01 10:52:52 UTC  CROP  P12 P12_c01.jpg scan_box=876,1464,1002,1539 size=700x417
2026-12-01 10:52:52 UTC  CROP  P13 P13_c01.jpg scan_box=646,1689,1067,1793 size=700x173
2026-12-01 10:52:52 UTC  CROP  P14 P14_c01.jpg scan_box=694,1792,791,1848 size=700x404
2026-12-01 10:52:53 UTC  CROP  P15 P15_c01.jpg scan_box=369,1845,477,1936 size=700x590 on=G05
2026-12-01 10:52:53 UTC  CROP  P16 P16_c01.jpg scan_box=960,1827,1374,1905 size=700x132 on=G05
2026-12-01 10:53:09 UTC  CROP  P17 P17_c01.jpg scan_box=957,2055,1063,2135 size=700x528
2026-12-01 10:53:09 UTC  CROP  P17 P17_c02.jpg scan_box=1218,2079,1319,2176 size=700x672
2026-12-01 10:53:10 UTC  CROP  P18 P18_c01.jpg scan_box=492,2175,592,2253 size=700x546
2026-12-01 10:53:10 UTC  CROP  P19 P19_c01.jpg scan_box=687,2152,829,2250 size=700x483
2026-12-01 10:53:10 UTC  CROP  P19 P19_c02.jpg scan_box=1252,2169,1314,2255 size=505x700
2026-12-01 10:53:11 UTC  CROP  P10 P10_c03.jpg scan_box=311,1081,678,1149 size=700x130 on=page.jpg
2026-12-01 10:53:11 UTC  CROP  P20 P20_c01.jpg scan_box=961,1815,1372,1927 size=700x191 on=page.jpg
2026-12-01 10:53:11 UTC  CROP  P02 P02_c01.jpg scan_box=814,65,1016,135 size=700x243
2026-12-01 10:53:12 UTC  CROP  P05 P05_c02.jpg scan_box=769,249,1102,304 size=700x116 on=G02
2026-12-01 10:53:54 UTC  READINGS  places=20 letters=34 seen_sha256=ada4316d92c9db7cafe2fc07fe796ca600a6c3e12881fe6fa8718bbcdf5dbfb2
2026-12-01 10:54:21 UTC  CROP  P01 P01_c01.jpg scan_box=313,47,420,126 size=700x517
2026-12-01 10:54:22 UTC  CROP  P14 P14_c02.jpg scan_box=546,1796,668,1850 size=700x310
2026-12-01 10:54:22 UTC  CROP  P14 P14_c03.jpg scan_box=1261,1782,1406,1846 size=700x309
2026-12-01 10:54:22 UTC  CROP  P02 P02_c02.jpg scan_box=777,31,1053,160 size=700x327 on=page.jpg
2026-12-01 10:54:23 UTC  CROP  P09 P09_c02.jpg scan_box=740,905,987,993 size=700x249
2026-12-01 10:54:23 UTC  CROP  P07 P07_c02.jpg scan_box=1035,249,1109,301 size=700x492 on=G02
2026-12-01 10:55:24 UTC  APPLY  places=20 changed=7 page_sha256=8b8d1383907790a702c10a1bd92615cbe03ab8e0628aaefcaed321e588923855 answers_sha256=ef97107a2ab41e0dd42b80aa94cc42539bbb7c28525d267e728251a83a8ee400 unknown_commands=0
2026-12-01 10:55:25 UTC  DONE  all conditions hold
2026-12-01 11:25:16 UTC  DONE  all conditions hold
```
