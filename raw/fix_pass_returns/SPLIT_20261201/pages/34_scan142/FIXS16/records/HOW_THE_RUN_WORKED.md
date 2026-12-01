# How the run worked: FIXS16_34_142

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_142

Page: cote 34, scan 142. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:32 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-01 15:17:58 UTC  CROP  P02 P02_c01.jpg scan_box=948,34,1260,131 size=700x218
2026-12-01 15:18:00 UTC  CROP  P03 P03_c01.jpg scan_box=237,153,345,222 size=700x447
2026-12-01 15:18:02 UTC  CROP  P04 P04_c01.jpg scan_box=1300,145,1610,227 size=700x185
2026-12-01 15:18:03 UTC  CROP  P04 P04_c02.jpg scan_box=254,218,572,295 size=700x169
2026-12-01 15:18:04 UTC  CROP  P06 P06_c01.jpg scan_box=920,269,1293,353 size=700x158
2026-12-01 15:18:05 UTC  CROP  P07 P07_c01.jpg scan_box=255,374,400,460 size=700x415
2026-12-01 15:18:06 UTC  CROP  P08 P08_c01.jpg scan_box=1204,351,1499,456 size=700x249
2026-12-01 15:18:06 UTC  CROP  P09 P09_c01.jpg scan_box=541,453,658,516 size=700x377
2026-12-01 15:18:07 UTC  CROP  P11 P11_c01.jpg scan_box=1502,484,1668,612 size=700x540
2026-12-01 15:18:08 UTC  CROP  P13 P13_c01.jpg scan_box=700,716,860,769 size=700x232
2026-12-01 15:18:08 UTC  CROP  P18 P18_c01.jpg scan_box=1419,825,1571,914 size=700x410
2026-12-01 15:18:09 UTC  CROP  P19 P19_c01.jpg scan_box=864,979,1051,1066 size=700x326
2026-12-01 15:18:12 UTC  CROP  P20 P20_c01.jpg scan_box=250,1098,383,1166 size=700x358
2026-12-01 15:18:13 UTC  CROP  P21 P21_c01.jpg scan_box=649,1066,936,1150 size=700x205
2026-12-01 15:18:14 UTC  CROP  P24 P24_c01.jpg scan_box=565,1230,903,1321 size=700x188
2026-12-01 15:18:16 UTC  CROP  P27 P27_c01.jpg scan_box=763,1254,954,1378 size=700x454
2026-12-01 15:18:17 UTC  CROP  P30 P30_c01.jpg scan_box=425,1391,695,1473 size=700x213
2026-12-01 15:18:18 UTC  CROP  P31 P31_c01.jpg scan_box=976,1443,1353,1517 size=700x137
2026-12-01 15:18:18 UTC  CROP  P33 P33_c01.jpg scan_box=648,1529,1061,1618 size=700x151
2026-12-01 15:18:54 UTC  READINGS  places=18 letters=31 seen_sha256=b35e2169ed66204665af854f894231233ecb53f7cbf024cbc4d67db5e8465f78
2026-12-01 15:19:36 UTC  CROP  P04 P04_c03.jpg scan_box=1434,155,1609,211 size=700x224
2026-12-01 15:19:37 UTC  CROP  P20 P20_c02.jpg scan_box=250,1073,516,1178 size=700x276
2026-12-01 15:19:38 UTC  CROP  P21 P21_c02.jpg scan_box=751,1063,1006,1133 size=700x192
2026-12-01 15:19:38 UTC  CROP  P24 P24_c02.jpg scan_box=666,1220,949,1316 size=700x237
2026-12-01 15:19:39 UTC  CROP  P33 P33_c02.jpg scan_box=740,1527,977,1607 size=700x236
2026-12-01 15:20:43 UTC  APPLY  places=18 changed=6 page_sha256=6ac5b7f3e70106aeb9978901c627e0b400ef750e1d798b97b703616f94e59b65 answers_sha256=4cbc8e310ec1f634e72458f0199bec439519008849d18a3aca4d11b71ebdfa40 unknown_commands=0
2026-12-01 15:20:47 UTC  DONE  all conditions hold
2026-12-01 15:23:51 UTC  DONE  all conditions hold
2026-12-01 15:26:11 UTC  DONE  all conditions hold
```
