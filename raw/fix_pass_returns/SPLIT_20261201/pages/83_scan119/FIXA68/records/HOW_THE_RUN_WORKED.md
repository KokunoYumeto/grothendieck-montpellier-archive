# How the run worked: FIXA68_83_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA68_83_119

Page: cote 83, scan 119. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:33:09 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=13
2026-12-01 15:33:59 UTC  CROP  P02 P02_c01.jpg scan_box=617,299,825,523 size=650x700
2026-12-01 15:33:59 UTC  CROP  P02 P02_c02.jpg scan_box=863,292,1187,382 size=700x194
2026-12-01 15:33:59 UTC  CROP  P02 P02_c03.jpg scan_box=1235,287,1455,374 size=700x277
2026-12-01 15:33:59 UTC  CROP  P02 P02_c04.jpg scan_box=852,421,1191,510 size=700x184
2026-12-01 15:33:59 UTC  CROP  P02 P02_c05.jpg scan_box=1227,421,1471,506 size=700x244
2026-12-01 15:33:59 UTC  CROP  P04 P04_c01.jpg scan_box=197,720,502,837 size=700x269
2026-12-01 15:33:59 UTC  CROP  P05 P05_c01.jpg scan_box=681,953,793,1049 size=700x600
2026-12-01 15:34:00 UTC  CROP  P05 P05_c02.jpg scan_box=1158,950,1305,1015 size=700x310
2026-12-01 15:34:00 UTC  CROP  P05 P05_c03.jpg scan_box=1446,895,1650,994 size=700x340
2026-12-01 15:34:00 UTC  CROP  P05 P05_c04.jpg scan_box=1343,984,1603,1069 size=700x229
2026-12-01 15:34:00 UTC  CROP  P05 P05_c05.jpg scan_box=1431,880,1679,1048 size=700x474 on=page.jpg
2026-12-01 15:34:37 UTC  CROP  P07 P07_c01.jpg scan_box=625,1301,720,1449 size=449x700
2026-12-01 15:34:37 UTC  CROP  P07 P07_c02.jpg scan_box=793,1242,972,1339 size=700x379
2026-12-01 15:34:37 UTC  CROP  P07 P07_c03.jpg scan_box=842,1347,963,1452 size=700x607
2026-12-01 15:34:37 UTC  CROP  P08 P08_c01.jpg scan_box=894,1685,1050,1765 size=700x359
2026-12-01 15:34:37 UTC  CROP  P09 P09_c01.jpg scan_box=1398,1661,1536,1746 size=700x431
2026-12-01 15:34:37 UTC  CROP  P11 P11_c01.jpg scan_box=208,2019,318,2130 size=694x700
2026-12-01 15:34:37 UTC  CROP  P12 P12_c01.jpg scan_box=373,1993,540,2095 size=700x428
2026-12-01 15:34:37 UTC  CROP  P13 P13_c01.jpg scan_box=746,1987,853,2090 size=700x674
2026-12-01 15:34:37 UTC  CROP  P14 P14_c01.jpg scan_box=1222,1978,1373,2067 size=700x413
2026-12-01 15:34:37 UTC  CROP  P16 P16_c01.jpg scan_box=1099,2217,1189,2309 size=685x700
2026-12-01 15:34:37 UTC  CROP  P18 P18_c01.jpg scan_box=1287,2252,1408,2338 size=700x498
2026-12-01 15:34:37 UTC  CROP  P19 P19_c01.jpg scan_box=1481,2255,1560,2344 size=621x700
2026-12-01 15:34:37 UTC  CROP  P20 P20_c01.jpg scan_box=94,1284,477,1479 size=700x356 on=G02
2026-12-01 15:34:38 UTC  CROP  P20 P20_c02.jpg scan_box=107,1254,471,1514 size=700x500
2026-12-01 15:35:04 UTC  CROP  P02 P02_c06.jpg scan_box=204,462,406,533 size=700x246
2026-12-01 15:35:04 UTC  CROP  P04 P04_c02.jpg scan_box=208,735,292,832 size=606x700
2026-12-01 15:35:04 UTC  CROP  P04 P04_c03.jpg scan_box=293,723,386,840 size=556x700
2026-12-01 15:35:04 UTC  CROP  P05 P05_c06.jpg scan_box=1549,911,1609,975 size=656x700
2026-12-01 15:35:04 UTC  CROP  P09 P09_c02.jpg scan_box=1460,1657,1533,1746 size=574x700
2026-12-01 15:35:04 UTC  CROP  P12 P12_c02.jpg scan_box=430,1996,534,2081 size=700x572
2026-12-01 15:35:04 UTC  CROP  P20 P20_c03.jpg scan_box=119,1350,459,1510 size=700x329
2026-12-01 15:35:47 UTC  READINGS  places=14 letters=20 seen_sha256=e8b1a625334ed6d94896851b2055ffac2be5dc6c30c36cfd7f7b0bceb2c92595
2026-12-01 15:36:55 UTC  CROP  P20 P20_c04.jpg scan_box=289,1283,425,1359 size=700x391 on=G02
2026-12-01 15:36:55 UTC  CROP  P05 P05_c07.jpg scan_box=1575,888,1675,1004 size=603x700 on=page.jpg
2026-12-01 15:36:55 UTC  CROP  P09 P09_c03.jpg scan_box=1316,1322,1579,1446 size=700x330 on=page.jpg
2026-12-01 15:36:55 UTC  CROP  P12 P12_c03.jpg scan_box=387,2010,514,2087 size=700x424 on=G04
2026-12-01 15:37:22 UTC  CROP  P09 P09_c04.jpg scan_box=1375,1656,1539,1772 size=700x495 on=page.jpg
2026-12-01 15:37:22 UTC  CROP  P20 P20_c05.jpg scan_box=303,1318,443,1382 size=700x320
2026-12-01 15:37:22 UTC  CROP  P12 P12_c04.jpg scan_box=223,2035,339,2124 size=700x537 on=G03
2026-12-01 15:38:13 UTC  APPLY  places=14 changed=5 page_sha256=2e3aebd747556e7e68597e438fcb9f7a69ae66ca323074887165a3e881e1f165 answers_sha256=00d7fe7fcf8477961826f502eda6390e4f337214be0df79957390fa21d9f479e unknown_commands=0
2026-12-01 15:38:47 UTC  APPLY  places=14 changed=6 page_sha256=20a50522aad60e5666aaa3493f9eddf37bf01ab031497541f43c1b5e764ed044 answers_sha256=3f5b888ccb17e2567646a597867081590ee387dc33b38ac188cf75a48920088b unknown_commands=0
2026-12-01 15:39:10 UTC  DONE  all conditions hold
2026-12-01 15:39:40 UTC  DONE  all conditions hold
```
