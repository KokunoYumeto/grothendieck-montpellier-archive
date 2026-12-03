# How the run worked: Q29_01_29_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_01_29_030

Page: cote 29, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 15:43:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:47 UTC  PLACES  places=17 pictures=7 his=1 placed_by_map=24
2026-12-03 15:35:01 UTC  CROP  P05 P05_c01.jpg scan_box=846,706,994,768 size=700x293
2026-12-03 15:35:01 UTC  CROP  P06 P06_c01.jpg scan_box=532,780,663,846 size=700x353
2026-12-03 15:35:02 UTC  CROP  P07 P07_c01.jpg scan_box=352,852,707,923 size=700x140
2026-12-03 15:35:02 UTC  CROP  P09 P09_c01.jpg scan_box=991,916,1155,982 size=700x282
2026-12-03 15:35:03 UTC  CROP  P10 P10_c01.jpg scan_box=1018,1048,1216,1120 size=700x255
2026-12-03 15:35:03 UTC  CROP  P11 P11_c01.jpg scan_box=1176,1266,1267,1339 size=700x562
2026-12-03 15:35:03 UTC  CROP  P13 P13_c01.jpg scan_box=250,1529,532,1621 size=700x228
2026-12-03 15:35:04 UTC  CROP  P14 P14_c01.jpg scan_box=781,1547,952,1627 size=700x327
2026-12-03 15:35:04 UTC  CROP  P15 P15_c01.jpg scan_box=1362,1513,1652,1610 size=700x234
2026-12-03 15:35:05 UTC  CROP  P16 P16_c01.jpg scan_box=836,1617,988,1690 size=700x336
2026-12-03 15:35:05 UTC  CROP  P17 P17_c01.jpg scan_box=986,1618,1108,1687 size=700x396
2026-12-03 15:35:05 UTC  CROP  P18 P18_c01.jpg scan_box=251,1767,359,1839 size=700x467
2026-12-03 15:35:06 UTC  CROP  P19 P19_c01.jpg scan_box=546,1766,638,1835 size=700x525
2026-12-03 15:35:06 UTC  CROP  P20 P20_c01.jpg scan_box=812,1763,947,1839 size=700x394
2026-12-03 15:35:06 UTC  CROP  P22 P22_c01.jpg scan_box=1446,1820,1570,1906 size=700x485
2026-12-03 15:35:06 UTC  CROP  P23 P23_c01.jpg scan_box=1426,1833,1670,1910 size=700x221 on=page.jpg
2026-12-03 15:35:07 UTC  CROP  P24 P24_c01.jpg scan_box=1110,1891,1566,1968 size=700x118
2026-12-03 15:36:50 UTC  CROP  X01 X01_c01.jpg scan_box=1522,1551,1605,1604 size=700x447 on=G07
2026-12-03 15:36:52 UTC  READINGS  places=17 letters=33 seen_sha256=f4ed2b309c2b349c393c7209fad01915c3fcf117b1d8a97f0b1a135250cc72c2
2026-12-03 15:39:17 UTC  CROP  X02 X02_c01.jpg scan_box=1163,247,1666,419 size=700x239 on=page.jpg
2026-12-03 15:40:44 UTC  APPLY  places=17 changed=6 page_sha256=865b65f91bafa8d15e69d3913bbb46e4d194bcb4d6820b02fb1f0cba49812c14 answers_sha256=9242ef6b14ae1a0caa794c7fa9331b258a766cabeee67886243b48519d49fbc2 unknown_commands=0
2026-12-03 15:40:45 UTC  DONE  all conditions hold
2026-12-03 15:43:00 UTC  DONE  all conditions hold
```
