# How the run worked: Q51_04_51_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_04_51_021

Page: cote 51, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:01 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=26
2026-12-02 11:45:39 UTC  CROP  P01 P01_c01.jpg scan_box=770,161,988,277 size=700x372
2026-12-02 11:45:39 UTC  CROP  P02 P02_c01.jpg scan_box=1194,206,1299,274 size=700x453
2026-12-02 11:45:39 UTC  CROP  P03 P03_c01.jpg scan_box=1322,215,1541,291 size=700x243
2026-12-02 11:45:39 UTC  CROP  P04 P04_c01.jpg scan_box=479,303,708,395 size=700x281
2026-12-02 11:45:39 UTC  CROP  P06 P06_c01.jpg scan_box=479,410,781,500 size=700x209
2026-12-02 11:45:40 UTC  CROP  P07 P07_c01.jpg scan_box=1020,415,1207,500 size=700x318
2026-12-02 11:45:40 UTC  CROP  P08 P08_c01.jpg scan_box=1453,412,1633,506 size=700x366
2026-12-02 11:45:40 UTC  CROP  P11 P11_c01.jpg scan_box=382,1005,481,1062 size=700x403
2026-12-02 11:45:40 UTC  CROP  P12 P12_c01.jpg scan_box=678,973,856,1043 size=700x275
2026-12-02 11:45:40 UTC  CROP  P13 P13_c01.jpg scan_box=1424,962,1581,1059 size=700x432
2026-12-02 11:45:41 UTC  CROP  P14 P14_c01.jpg scan_box=1317,1060,1598,1140 size=700x199
2026-12-02 11:45:41 UTC  CROP  P15 P15_c01.jpg scan_box=1337,1260,1700,1376 size=700x224
2026-12-02 11:45:41 UTC  CROP  P16 P16_c01.jpg scan_box=397,1503,495,1574 size=700x507
2026-12-02 11:45:41 UTC  CROP  P17 P17_c01.jpg scan_box=1020,1577,1302,1666 size=700x221
2026-12-02 11:45:41 UTC  CROP  P19 P19_c01.jpg scan_box=441,1823,537,1888 size=700x474
2026-12-02 11:45:41 UTC  CROP  P20 P20_c01.jpg scan_box=796,1758,1061,1858 size=700x264
2026-12-02 11:45:42 UTC  CROP  P22 P22_c01.jpg scan_box=1565,1773,1719,1863 size=700x409
2026-12-02 11:45:42 UTC  CROP  P23 P23_c01.jpg scan_box=570,1906,820,1973 size=700x188
2026-12-02 11:45:42 UTC  CROP  P24 P24_c01.jpg scan_box=471,1974,879,2056 size=700x141
2026-12-02 11:45:42 UTC  CROP  P25 P25_c01.jpg scan_box=580,2049,852,2142 size=700x239
2026-12-02 11:45:42 UTC  CROP  P26 P26_c01.jpg scan_box=973,2033,1651,2145 size=700x116
2026-12-02 11:45:42 UTC  CROP  P27 P27_c01.jpg scan_box=31,2019,426,2208 size=700x335 on=page.jpg
2026-12-02 11:46:57 UTC  CROP  P22 P22_c02.jpg scan_box=501,1866,843,1912 size=700x94
2026-12-02 11:46:57 UTC  CROP  P26 P26_c02.jpg scan_box=1306,2129,1613,2207 size=700x178
2026-12-02 11:46:57 UTC  CROP  P27 P27_c02.jpg scan_box=212,2086,390,2177 size=700x358 on=page.jpg
2026-12-02 11:47:37 UTC  READINGS  places=22 letters=43 seen_sha256=52bbd10484c9e810eaaf6fc0a585d410d589b5217715c10c434d22f047833326
2026-12-02 11:50:39 UTC  APPLY  places=22 changed=7 page_sha256=f3ea0044f3be0d0979cbe529bdec4b850763d8e698cd114b2eeb89435d8f6792 answers_sha256=cc5196b1c49a97f0d8cb9bdcdcbcd94f34f69419728a1bdbd50fc4c46700e111 unknown_commands=0
2026-12-02 11:50:40 UTC  DONE  all conditions hold
2026-12-02 12:02:22 UTC  DONE  all conditions hold
```
