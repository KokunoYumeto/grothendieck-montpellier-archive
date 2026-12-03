# How the run worked: Q137_13_137_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_13_137_064

Page: cote 137, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 09:33:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:21:44 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=34
2026-12-03 09:23:23 UTC  CROP  P01 P01_c01.jpg scan_box=220,64,536,134 size=700x155
2026-12-03 09:23:23 UTC  CROP  P02 P02_c01.jpg scan_box=803,31,926,111 size=700x455
2026-12-03 09:23:24 UTC  CROP  P03 P03_c01.jpg scan_box=600,130,710,191 size=700x388
2026-12-03 09:23:24 UTC  CROP  P04 P04_c01.jpg scan_box=846,126,1390,185 size=700x76
2026-12-03 09:23:24 UTC  CROP  P06 P06_c01.jpg scan_box=268,315,364,394 size=700x576 on=G01
2026-12-03 09:23:25 UTC  CROP  P07 P07_c01.jpg scan_box=880,312,1014,384 size=700x376 on=G01
2026-12-03 09:23:25 UTC  CROP  P10 P10_c01.jpg scan_box=499,521,667,578 size=700x238
2026-12-03 09:23:25 UTC  CROP  P11 P11_c01.jpg scan_box=953,527,1360,624 size=700x167
2026-12-03 09:23:26 UTC  CROP  P12 P12_c01.jpg scan_box=1127,621,1249,687 size=700x379
2026-12-03 09:23:26 UTC  CROP  P13 P13_c01.jpg scan_box=289,736,617,794 size=700x124 on=G02
2026-12-03 09:23:27 UTC  CROP  P14 P14_c01.jpg scan_box=1135,751,1267,837 size=700x456 on=G02
2026-12-03 09:23:27 UTC  CROP  P15 P15_c01.jpg scan_box=564,852,910,937 size=700x172
2026-12-03 09:23:27 UTC  CROP  P15 P15_c02.jpg scan_box=914,850,1243,935 size=700x181
2026-12-03 09:23:28 UTC  CROP  P17 P17_c01.jpg scan_box=285,958,512,1018 size=700x185
2026-12-03 09:23:28 UTC  CROP  P18 P18_c01.jpg scan_box=852,999,1332,1053 size=700x79
2026-12-03 09:23:28 UTC  CROP  P20 P20_c01.jpg scan_box=299,1352,478,1433 size=700x317
2026-12-03 09:23:29 UTC  CROP  P22 P22_c01.jpg scan_box=982,1417,1440,1526 size=700x167
2026-12-03 09:23:29 UTC  CROP  P23 P23_c01.jpg scan_box=445,1592,677,1666 size=700x223
2026-12-03 09:23:30 UTC  CROP  P24 P24_c01.jpg scan_box=676,1597,918,1684 size=700x252
2026-12-03 09:23:30 UTC  CROP  P25 P25_c01.jpg scan_box=934,1595,1055,1677 size=700x474
2026-12-03 09:24:47 UTC  CROP  P16 P16_c01.jpg scan_box=1240,845,1480,942 size=700x283 on=page.jpg
2026-12-03 09:24:47 UTC  CROP  P26 P26_c01.jpg scan_box=1262,1705,1458,1781 size=700x271 on=G05
2026-12-03 09:24:47 UTC  CROP  P27 P27_c01.jpg scan_box=298,1873,415,1941 size=700x407
2026-12-03 09:24:48 UTC  CROP  P28 P28_c01.jpg scan_box=438,1869,540,1938 size=700x474
2026-12-03 09:24:48 UTC  CROP  P30 P30_c01.jpg scan_box=1269,1855,1398,1914 size=700x320
2026-12-03 09:24:48 UTC  CROP  P31 P31_c01.jpg scan_box=671,1948,1185,2033 size=700x116
2026-12-03 09:24:49 UTC  CROP  P31 P31_c02.jpg scan_box=1148,1914,1354,1981 size=700x228
2026-12-03 09:24:49 UTC  CROP  P32 P32_c01.jpg scan_box=1280,1957,1364,2023 size=700x550
2026-12-03 09:24:50 UTC  CROP  X01 X01_c01.jpg scan_box=1343,2094,1491,2205 size=700x525 on=page.jpg
2026-12-03 09:25:58 UTC  CROP  P22 P22_c02.jpg scan_box=1280,1417,1379,1502 size=700x601
2026-12-03 09:25:58 UTC  CROP  P24 P24_c02.jpg scan_box=822,1598,936,1707 size=700x669
2026-12-03 09:25:59 UTC  CROP  P32 P32_c02.jpg scan_box=1273,1944,1409,2027 size=700x427
2026-12-03 09:26:46 UTC  READINGS  places=28 letters=52 seen_sha256=e882b6e06424006e923487e7c2941ffe9e52abf1bc18f6966711f63611bce50f
2026-12-03 09:30:08 UTC  CROP  X02 X02_c01.jpg scan_box=240,181,511,252 size=700x183 on=G01
2026-12-03 09:30:08 UTC  CROP  X03 X03_c01.jpg scan_box=569,773,1002,849 size=700x123 on=G02
2026-12-03 09:33:16 UTC  APPLY  places=28 changed=18 page_sha256=8d6d7d44fc2bd1943760f51360787cb4c11e8641f4dea97c8282c7ac6690a4ea answers_sha256=febab87aa2cfe76d0b665e2e00b63de820779acbf563e9a14fb65d97c2eae99c unknown_commands=0
2026-12-03 09:33:16 UTC  DONE  all conditions hold
```
