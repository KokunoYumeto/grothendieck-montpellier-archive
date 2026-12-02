# How the run worked: Q121_08_121_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_08_121_061

Page: cote 121, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:34 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=23
2026-12-02 08:35:57 UTC  CROP  P01 P01_c01.jpg scan_box=634,124,867,264 size=700x421
2026-12-02 08:35:57 UTC  CROP  P02 P02_c01.jpg scan_box=1193,243,1552,340 size=700x189
2026-12-02 08:35:57 UTC  CROP  P03 P03_c01.jpg scan_box=793,320,1061,396 size=700x199
2026-12-02 08:35:58 UTC  CROP  P04 P04_c01.jpg scan_box=352,403,688,492 size=700x185
2026-12-02 08:35:58 UTC  CROP  P05 P05_c01.jpg scan_box=1122,368,1592,472 size=700x155
2026-12-02 08:35:59 UTC  CROP  P06 P06_c01.jpg scan_box=798,462,1486,585 size=700x125
2026-12-02 08:35:59 UTC  CROP  P07 P07_c01.jpg scan_box=521,646,971,745 size=700x154
2026-12-02 08:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=613,754,888,976 size=700x565
2026-12-02 08:35:59 UTC  CROP  P09 P09_c01.jpg scan_box=306,955,436,1020 size=700x350
2026-12-02 08:36:00 UTC  CROP  P10 P10_c01.jpg scan_box=1118,934,1317,1027 size=700x327
2026-12-02 08:36:00 UTC  CROP  P11 P11_c01.jpg scan_box=1093,1404,1292,1484 size=700x281
2026-12-02 08:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=1363,1397,1554,1479 size=700x301
2026-12-02 08:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=1296,1587,1439,1666 size=700x387
2026-12-02 08:36:01 UTC  CROP  P15 P15_c01.jpg scan_box=375,1721,631,1800 size=700x216
2026-12-02 08:36:01 UTC  CROP  P18 P18_c01.jpg scan_box=1081,1787,1398,1862 size=700x166
2026-12-02 08:36:01 UTC  CROP  P20 P20_c01.jpg scan_box=40,2014,459,2095 size=700x135
2026-12-02 08:36:01 UTC  CROP  P20 P20_c02.jpg scan_box=626,1982,1340,2074 size=700x90
2026-12-02 08:36:02 UTC  CROP  P21 P21_c01.jpg scan_box=1305,1999,1533,2107 size=700x332
2026-12-02 08:36:02 UTC  CROP  P21 P21_c02.jpg scan_box=1032,2167,1314,2253 size=700x213
2026-12-02 08:36:02 UTC  CROP  P22 P22_c01.jpg scan_box=1168,2245,1370,2346 size=700x350
2026-12-02 08:36:02 UTC  CROP  P24 P24_c01.jpg scan_box=1338,312,1522,420 size=700x411 on=page.jpg
2026-12-02 08:36:32 UTC  CROP  P24 P24_c02.jpg scan_box=1436,2091,1663,2205 size=700x352 on=G05
2026-12-02 08:36:32 UTC  CROP  P24 P24_c03.jpg scan_box=1388,2246,1661,2332 size=700x221 on=G05
2026-12-02 08:36:32 UTC  CROP  P21 P21_c03.jpg scan_box=1302,2197,1368,2250 size=700x562
2026-12-02 08:36:33 UTC  CROP  P21 P21_c04.jpg scan_box=352,2256,680,2337 size=700x173
2026-12-02 08:38:19 UTC  READINGS  places=19 letters=37 seen_sha256=4a813098deb643b9c1b1212e918a2a137e352e24c0f7b8241f7458ced1901084
2026-12-02 08:40:31 UTC  CROP  P24 P24_c04.jpg scan_box=52,2021,456,2096 size=700x130 on=G05
2026-12-02 08:40:31 UTC  CROP  X01 X01_c01.jpg scan_box=1003,414,1283,471 size=700x142 on=G02
2026-12-02 08:40:31 UTC  CROP  X02 X02_c01.jpg scan_box=1065,1933,1540,2009 size=700x112 on=G05
2026-12-02 08:42:44 UTC  APPLY  places=19 changed=15 page_sha256=c47c16e9919a13be2fbb5bfbf54dee8ab9625bf37f3683732d54440c5605aaf0 answers_sha256=7562784d2dcc996575e11e5490e240ad201a396df2efff088b769961a6162c0d unknown_commands=0
2026-12-02 08:42:44 UTC  DONE  all conditions hold
2026-12-02 09:03:14 UTC  DONE  all conditions hold
```
