# How the run worked: Q156x8_13_156-8_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_13_156-8_069

Page: cote 156-8, scan 69. Written by tools/done.py from out/progress.log, 2026-12-03 12:15:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:08:40 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=20
2026-12-03 12:10:04 UTC  CROP  P02 P02_c01.jpg scan_box=1078,298,1230,411 size=700x520
2026-12-03 12:10:04 UTC  CROP  P03 P03_c01.jpg scan_box=1025,418,1168,502 size=700x411
2026-12-03 12:10:04 UTC  CROP  P05 P05_c01.jpg scan_box=1306,512,1424,628 size=700x688
2026-12-03 12:10:04 UTC  CROP  P07 P07_c01.jpg scan_box=190,774,789,933 size=700x186
2026-12-03 12:10:04 UTC  CROP  P07 P07_c02.jpg scan_box=730,762,1339,881 size=700x137
2026-12-03 12:10:04 UTC  CROP  P10 P10_c01.jpg scan_box=609,1149,685,1235 size=619x700
2026-12-03 12:10:05 UTC  CROP  P10 P10_c02.jpg scan_box=1062,1128,1133,1234 size=469x700
2026-12-03 12:10:05 UTC  CROP  P11 P11_c01.jpg scan_box=656,1330,759,1429 size=700x673
2026-12-03 12:10:05 UTC  CROP  P11 P11_c02.jpg scan_box=1200,1313,1285,1403 size=661x700
2026-12-03 12:10:05 UTC  CROP  P12 P12_c01.jpg scan_box=349,1477,513,1570 size=700x397
2026-12-03 12:10:05 UTC  CROP  P14 P14_c01.jpg scan_box=465,1628,846,1743 size=700x211
2026-12-03 12:10:05 UTC  CROP  P14 P14_c02.jpg scan_box=924,1634,1150,1726 size=700x285
2026-12-03 12:10:06 UTC  CROP  P15 P15_c01.jpg scan_box=343,1745,687,1854 size=700x222
2026-12-03 12:10:06 UTC  CROP  P16 P16_c01.jpg scan_box=541,1838,915,1936 size=700x183
2026-12-03 12:10:06 UTC  CROP  P17 P17_c01.jpg scan_box=524,1962,673,2034 size=700x338
2026-12-03 12:10:06 UTC  CROP  P18 P18_c01.jpg scan_box=1041,1998,1384,2127 size=700x263
2026-12-03 12:10:06 UTC  CROP  P19 P19_c01.jpg scan_box=374,2119,947,2207 size=700x108
2026-12-03 12:10:06 UTC  CROP  P20 P20_c01.jpg scan_box=1166,2201,1480,2292 size=700x203
2026-12-03 12:10:06 UTC  CROP  P21 P21_c01.jpg scan_box=28,737,256,1003 size=600x700 on=G02
2026-12-03 12:10:07 UTC  CROP  P22 P22_c01.jpg scan_box=59,2034,327,2328 size=638x700 on=G04
2026-12-03 12:11:30 UTC  READINGS  places=18 letters=33 seen_sha256=da64f34a2c11f61b221c4e567dd01ffd97d6a1b376051410bb9cbade45c235e6
2026-12-03 12:13:04 UTC  CROP  P07 P07_c03.jpg scan_box=1302,758,1484,849 size=700x350
2026-12-03 12:13:04 UTC  CROP  P16 P16_c02.jpg scan_box=739,1845,903,1942 size=700x414
2026-12-03 12:13:05 UTC  CROP  P22 P22_c02.jpg scan_box=81,2071,310,2320 size=644x700 on=G04
2026-12-03 12:15:01 UTC  APPLY  places=18 changed=7 page_sha256=0e53bc9c42f4fdcf154508b1aef55f9dcced82d6b949d82dc6cc53f8a322de95 answers_sha256=034e875d977f15474f06a97efef34afac53406333b8266e21f8c5efdb7e6a27e unknown_commands=0
2026-12-03 12:15:01 UTC  DONE  all conditions hold
2026-12-03 12:15:45 UTC  DONE  all conditions hold
```
