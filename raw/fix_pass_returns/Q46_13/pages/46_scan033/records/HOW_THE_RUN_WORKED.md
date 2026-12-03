# How the run worked: Q46_13_46_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_13_46_033

Page: cote 46, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:42:04 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=27
2026-12-03 14:43:24 UTC  CROP  P03 P03_c01.jpg scan_box=717,228,969,305 size=700x214
2026-12-03 14:43:24 UTC  CROP  P05 P05_c01.jpg scan_box=1139,350,1381,423 size=700x211
2026-12-03 14:43:24 UTC  CROP  P06 P06_c01.jpg scan_box=832,456,986,514 size=700x264
2026-12-03 14:43:24 UTC  CROP  P06 P06_c02.jpg scan_box=961,558,1164,647 size=700x307
2026-12-03 14:43:24 UTC  CROP  P07 P07_c01.jpg scan_box=840,635,924,709 size=700x617 on=G01
2026-12-03 14:43:25 UTC  CROP  P09 P09_c01.jpg scan_box=236,779,477,862 size=700x241
2026-12-03 14:43:25 UTC  CROP  P10 P10_c01.jpg scan_box=560,947,759,1056 size=700x383
2026-12-03 14:43:25 UTC  CROP  P11 P11_c01.jpg scan_box=224,1118,530,1204 size=700x197
2026-12-03 14:43:25 UTC  CROP  P14 P14_c01.jpg scan_box=1224,1039,1660,1180 size=700x226
2026-12-03 14:43:25 UTC  CROP  P15 P15_c01.jpg scan_box=502,1201,1001,1291 size=700x126
2026-12-03 14:43:25 UTC  CROP  P16 P16_c01.jpg scan_box=967,1192,1407,1288 size=700x153 on=G03
2026-12-03 14:43:26 UTC  CROP  P17 P17_c01.jpg scan_box=261,1420,572,1545 size=700x281
2026-12-03 14:43:26 UTC  CROP  P17 P17_c02.jpg scan_box=583,1394,835,1517 size=700x342
2026-12-03 14:43:26 UTC  CROP  P18 P18_c01.jpg scan_box=1465,1320,1619,1375 size=700x250
2026-12-03 14:43:26 UTC  CROP  P19 P19_c01.jpg scan_box=1232,1371,1445,1446 size=700x246
2026-12-03 14:43:26 UTC  CROP  P20 P20_c01.jpg scan_box=1295,1482,1631,1546 size=700x133
2026-12-03 14:43:27 UTC  CROP  P21 P21_c01.jpg scan_box=436,1623,546,1677 size=700x344
2026-12-03 14:43:27 UTC  CROP  P25 P25_c01.jpg scan_box=634,1821,1310,1897 size=700x79
2026-12-03 14:43:27 UTC  CROP  P26 P26_c01.jpg scan_box=452,1909,665,1994 size=700x279
2026-12-03 14:43:27 UTC  CROP  P27 P27_c01.jpg scan_box=1501,2027,1675,2090 size=700x253
2026-12-03 14:45:30 UTC  READINGS  places=18 letters=36 seen_sha256=0236bbb5955bcc298c3598ff11f80f7c3a7ad981b1c77393c2c76ba673a8fbd4
2026-12-03 14:47:26 UTC  CROP  P17 P17_c03.jpg scan_box=280,1317,796,1408 size=700x123
2026-12-03 14:47:26 UTC  CROP  X01 X01_c01.jpg scan_box=335,229,539,305 size=700x261 on=G01
2026-12-03 14:50:09 UTC  APPLY  places=18 changed=10 page_sha256=8050c3190f81f95ec41115605cf6677b229b6364ae1e1575bd5ced1e8edeae77 answers_sha256=c357550ff34e4bddf5571247c361d63a4363fac54f6330ba8149034e053edacb unknown_commands=0
2026-12-03 14:50:10 UTC  DONE  all conditions hold
```
