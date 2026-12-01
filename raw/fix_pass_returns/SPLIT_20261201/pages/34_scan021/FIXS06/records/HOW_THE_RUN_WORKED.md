# How the run worked: FIXS06_34_021

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_021

Page: cote 34, scan 21. Written by tools/done.py from out/progress.log, 2026-12-01 11:09:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:32:23 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=0
2026-12-01 10:32:59 UTC  CROP  P02 P02_c01.jpg scan_box=831,128,921,196 size=700x529 on=G01
2026-12-01 10:32:59 UTC  CROP  P03 P03_c01.jpg scan_box=800,302,1028,386 size=700x258
2026-12-01 10:32:59 UTC  CROP  P05 P05_c01.jpg scan_box=898,595,982,662 size=700x558
2026-12-01 10:33:00 UTC  CROP  P08 P08_c01.jpg scan_box=665,749,1038,879 size=700x244
2026-12-01 10:33:00 UTC  CROP  P09 P09_c01.jpg scan_box=279,787,516,884 size=700x286
2026-12-01 10:33:00 UTC  CROP  P10 P10_c01.jpg scan_box=756,840,987,966 size=700x382
2026-12-01 10:33:01 UTC  CROP  P10 P10_c02.jpg scan_box=1005,824,1281,907 size=700x211
2026-12-01 10:33:01 UTC  CROP  P11 P11_c01.jpg scan_box=520,885,660,995 size=700x550
2026-12-01 10:33:01 UTC  CROP  P12 P12_c01.jpg scan_box=868,899,962,972 size=700x544
2026-12-01 10:33:01 UTC  CROP  P13 P13_c01.jpg scan_box=424,970,596,1060 size=700x366
2026-12-01 10:33:01 UTC  CROP  P14 P14_c01.jpg scan_box=511,1099,722,1188 size=700x295 on=G03
2026-12-01 10:33:02 UTC  CROP  P15 P15_c01.jpg scan_box=512,1172,811,1251 size=700x185 on=G03
2026-12-01 10:33:02 UTC  CROP  P16 P16_c01.jpg scan_box=1219,1131,1506,1201 size=700x171 on=G03
2026-12-01 10:33:02 UTC  CROP  P17 P17_c01.jpg scan_box=283,1258,416,1349 size=700x479 on=G03
2026-12-01 10:33:02 UTC  CROP  P19 P19_c01.jpg scan_box=428,1604,765,1695 size=700x189 on=G04
2026-12-01 10:33:03 UTC  CROP  P20 P20_c01.jpg scan_box=508,1694,837,1787 size=700x198
2026-12-01 10:33:03 UTC  CROP  P21 P21_c01.jpg scan_box=425,1754,506,1814 size=700x519
2026-12-01 10:33:03 UTC  CROP  P22 P22_c01.jpg scan_box=574,1735,724,1830 size=700x443
2026-12-01 10:33:03 UTC  CROP  P23 P23_c01.jpg scan_box=1361,1727,1494,1805 size=700x411
2026-12-01 10:33:04 UTC  CROP  P25 P25_c01.jpg scan_box=800,1965,1005,2030 size=700x222
2026-12-01 10:33:04 UTC  CROP  P26 P26_c01.jpg scan_box=1478,2030,1575,2084 size=700x390 on=G05
2026-12-01 10:33:04 UTC  CROP  P27 P27_c01.jpg scan_box=667,2056,862,2122 size=700x237
2026-12-01 10:34:02 UTC  READINGS  places=27 letters=43 seen_sha256=760614263cb2254849605e0a87bb419b882597d827832f9eca569467044868f8
2026-12-01 10:34:47 UTC  CROP  P12 P12_c02.jpg scan_box=676,1837,760,1912 size=700x625 on=G05
2026-12-01 10:34:48 UTC  CROP  P10 P10_c03.jpg scan_box=647,853,750,933 size=700x544 on=G03
2026-12-01 10:34:49 UTC  CROP  P20 P20_c02.jpg scan_box=501,1699,678,1778 size=700x312
2026-12-01 10:34:49 UTC  CROP  P26 P26_c02.jpg scan_box=1482,2024,1549,2085 size=700x637 on=G05
2026-12-01 10:35:51 UTC  APPLY  places=27 changed=10 page_sha256=0b7b190ba8962204c76c4fd5344bb1a6520e6df04aac5d7eed578a4201aba5e1 answers_sha256=1654a300515a782844e1988e99b13e530fb2750c2483f2236e3666907582ae90 unknown_commands=0
2026-12-01 10:35:51 UTC  DONE  all conditions hold
2026-12-01 11:09:19 UTC  APPLY  places=27 changed=10 page_sha256=65e9fdf7809543b1b4150e408e59e2e4429be739978eb8bd7c14de4d383e31da answers_sha256=7317719bbdd2b997aa2521ed8d7897f4b74990623f0f6b065be7b8ffd5bfd45a unknown_commands=0
2026-12-01 11:09:19 UTC  DONE  all conditions hold
```
