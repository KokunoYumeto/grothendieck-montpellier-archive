# How the run worked: FIXA71_83_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA71_83_145

Page: cote 83, scan 145. Written by tools/done.py from out/progress.log, 2026-12-01 15:31:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:04:54 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=0
2026-12-01 11:06:29 UTC  CROP  P01 P01_c01.jpg scan_box=567,60,922,144 size=700x166
2026-12-01 11:06:31 UTC  CROP  P02 P02_c01.jpg scan_box=1346,153,1482,219 size=700x340
2026-12-01 11:06:33 UTC  CROP  P03 P03_c01.jpg scan_box=726,333,827,408 size=700x520
2026-12-01 11:06:36 UTC  CROP  P04 P04_c01.jpg scan_box=496,516,766,603 size=700x226
2026-12-01 11:06:37 UTC  CROP  P04 P04_c02.jpg scan_box=896,498,1213,583 size=700x188
2026-12-01 11:06:39 UTC  CROP  P05 P05_c01.jpg scan_box=674,583,981,663 size=700x182
2026-12-01 11:06:40 UTC  CROP  P05 P05_c02.jpg scan_box=950,572,1328,667 size=700x176
2026-12-01 11:06:41 UTC  CROP  P06 P06_c01.jpg scan_box=439,644,601,712 size=700x294 on=G03
2026-12-01 11:06:43 UTC  CROP  P07 P07_c01.jpg scan_box=534,724,734,837 size=700x396
2026-12-01 11:06:46 UTC  CROP  P08 P08_c01.jpg scan_box=787,727,980,821 size=700x341
2026-12-01 11:06:48 UTC  CROP  P09 P09_c01.jpg scan_box=1347,705,1519,782 size=700x313
2026-12-01 11:06:49 UTC  CROP  P10 P10_c01.jpg scan_box=253,840,547,946 size=700x252
2026-12-01 11:06:51 UTC  CROP  P11 P11_c01.jpg scan_box=663,807,1087,921 size=700x188
2026-12-01 11:06:52 UTC  CROP  P11 P11_c02.jpg scan_box=1069,803,1500,900 size=700x158
2026-12-01 11:06:53 UTC  CROP  P12 P12_c01.jpg scan_box=552,941,966,1098 size=700x265 on=page.jpg
2026-12-01 11:06:54 UTC  CROP  P12 P12_c02.jpg scan_box=969,889,1298,1026 size=700x291 on=page.jpg
2026-12-01 11:06:55 UTC  CROP  P12 P12_c03.jpg scan_box=637,1057,1411,1278 size=700x200 on=page.jpg
2026-12-01 11:07:46 UTC  CROP  P12 P12_c04.jpg scan_box=565,937,677,1058 size=648x700 on=page.jpg
2026-12-01 11:07:51 UTC  CROP  P12 P12_c05.jpg scan_box=1121,873,1382,1014 size=700x378 on=page.jpg
2026-12-01 11:07:52 UTC  CROP  P13 P13_c01.jpg scan_box=659,1367,1190,1464 size=700x128
2026-12-01 11:07:52 UTC  CROP  P14 P14_c01.jpg scan_box=264,1562,894,1683 size=700x134 on=page.jpg
2026-12-01 11:07:54 UTC  CROP  P15 P15_c01.jpg scan_box=565,1618,1242,1767 size=700x154 on=page.jpg
2026-12-01 11:07:58 UTC  CROP  P16 P16_c01.jpg scan_box=556,1819,910,2100 size=700x556 on=page.jpg
2026-12-01 11:08:00 UTC  CROP  P16 P16_c02.jpg scan_box=949,1839,1254,2092 size=700x581 on=page.jpg
2026-12-01 11:08:07 UTC  CROP  P17 P17_c01.jpg scan_box=707,2105,1198,2177 size=700x103 on=G06
2026-12-01 11:08:11 UTC  CROP  P18 P18_c01.jpg scan_box=360,2187,886,2312 size=700x166 on=page.jpg
2026-12-01 11:08:11 UTC  CROP  P18 P18_c02.jpg scan_box=861,2147,1447,2276 size=700x154 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P19 P19_c01.jpg scan_box=1190,404,1643,605 size=700x311 on=page.jpg
2026-12-01 11:08:12 UTC  CROP  P19 P19_c02.jpg scan_box=1194,584,1663,741 size=700x234 on=page.jpg
2026-12-01 11:08:14 UTC  CROP  P20 P20_c01.jpg scan_box=1330,1314,1663,1559 size=700x515 on=page.jpg
2026-12-01 11:08:50 UTC  CROP  P19 P19_c03.jpg scan_box=1418,540,1675,673 size=700x362 on=page.jpg
2026-12-01 11:08:51 UTC  CROP  P19 P19_c04.jpg scan_box=1434,617,1679,729 size=700x320 on=page.jpg
2026-12-01 11:08:52 UTC  CROP  P15 P15_c02.jpg scan_box=516,1658,781,1763 size=700x277 on=page.jpg
2026-12-01 11:08:53 UTC  CROP  P15 P15_c03.jpg scan_box=941,1622,1238,1735 size=700x266 on=page.jpg
2026-12-01 11:08:53 UTC  CROP  P01 P01_c02.jpg scan_box=758,85,914,140 size=700x247
2026-12-01 11:08:54 UTC  CROP  P17 P17_c02.jpg scan_box=352,2091,930,2184 size=700x113 on=page.jpg
2026-12-01 11:10:10 UTC  READINGS  places=20 letters=35 seen_sha256=ca7c32efa8a50b3d0264bcc38c5d43755d809167602b9a74c36067204594bdfa
2026-12-01 15:06:05 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=16
2026-12-01 15:06:53 UTC  READINGS  places=18 letters=31 seen_sha256=58b6add87a6b5bdd540625b6ab8d8d86b43d57c53e44c96f9492ac8d5d07653b
2026-12-01 15:08:19 UTC  APPLY  places=18 changed=5 page_sha256=0017aa66dba0193e983c5ba6c4a62767b8e7df08a6ef3bf66f6ee6f98f82ec8f answers_sha256=a1442242921d1d735ccc4952d8d7f29f3fdde2884068297cf1c5534f30debd6b unknown_commands=0
2026-12-01 15:08:36 UTC  APPLY  places=18 changed=5 page_sha256=cf10e40606aac6358af254d1f3282acf794d8f95b9593fc93e6aea7524bb6dc8 answers_sha256=209388b619dfaf7c770b02b793674e3ec4c5d2fff9bb42a68ec7ea56241f06df unknown_commands=0
2026-12-01 15:08:37 UTC  DONE  all conditions hold
2026-12-01 15:31:38 UTC  DONE  all conditions hold
```
