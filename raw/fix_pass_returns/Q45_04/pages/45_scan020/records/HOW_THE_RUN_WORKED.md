# How the run worked: Q45_04_45_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_04_45_020

Page: cote 45, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:10 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=29
2026-12-03 15:10:55 UTC  CROP  P01 P01_c01.jpg scan_box=762,90,836,162 size=700x681
2026-12-03 15:10:55 UTC  CROP  P02 P02_c01.jpg scan_box=942,90,1017,159 size=700x644
2026-12-03 15:10:56 UTC  CROP  P03 P03_c01.jpg scan_box=1342,82,1419,151 size=700x627
2026-12-03 15:10:56 UTC  CROP  P04 P04_c01.jpg scan_box=756,157,848,207 size=700x380
2026-12-03 15:10:56 UTC  CROP  P05 P05_c01.jpg scan_box=959,151,1063,219 size=700x458
2026-12-03 15:10:57 UTC  CROP  P07 P07_c01.jpg scan_box=1055,200,1613,264 size=700x80
2026-12-03 15:10:57 UTC  CROP  P08 P08_c01.jpg scan_box=806,268,881,339 size=700x663
2026-12-03 15:10:57 UTC  CROP  P09 P09_c01.jpg scan_box=238,345,1248,428 size=700x58
2026-12-03 15:10:57 UTC  CROP  P11 P11_c01.jpg scan_box=852,512,1087,589 size=700x229
2026-12-03 15:10:57 UTC  CROP  P12 P12_c01.jpg scan_box=891,618,1106,675 size=700x186
2026-12-03 15:10:58 UTC  CROP  P13 P13_c01.jpg scan_box=362,503,561,652 size=700x524 on=page.jpg
2026-12-03 15:10:58 UTC  CROP  P14 P14_c01.jpg scan_box=600,680,913,794 size=700x255
2026-12-03 15:10:58 UTC  CROP  P16 P16_c01.jpg scan_box=569,872,790,951 size=700x250
2026-12-03 15:10:58 UTC  CROP  P17 P17_c01.jpg scan_box=467,959,591,1057 size=700x553
2026-12-03 15:10:59 UTC  CROP  P20 P20_c01.jpg scan_box=1199,1098,1639,1188 size=700x143
2026-12-03 15:10:59 UTC  CROP  P21 P21_c01.jpg scan_box=439,1355,903,1450 size=700x143
2026-12-03 15:10:59 UTC  CROP  P22 P22_c01.jpg scan_box=623,1455,912,1525 size=700x170
2026-12-03 15:10:59 UTC  CROP  P24 P24_c01.jpg scan_box=611,1555,901,1627 size=700x174
2026-12-03 15:10:59 UTC  CROP  P25 P25_c01.jpg scan_box=954,1519,1194,1625 size=700x309
2026-12-03 15:11:00 UTC  CROP  P26 P26_c01.jpg scan_box=1329,1496,1591,1591 size=700x254
2026-12-03 15:11:00 UTC  CROP  P26 P26_c02.jpg scan_box=470,1660,748,1735 size=700x189
2026-12-03 15:11:00 UTC  CROP  P27 P27_c01.jpg scan_box=768,1638,873,1718 size=700x533
2026-12-03 15:11:00 UTC  CROP  P28 P28_c01.jpg scan_box=1276,1618,1503,1695 size=700x237
2026-12-03 15:11:00 UTC  CROP  P29 P29_c01.jpg scan_box=639,1725,845,1806 size=700x275
2026-12-03 15:11:01 UTC  CROP  P30 P30_c01.jpg scan_box=911,1718,1042,1786 size=700x363
2026-12-03 15:11:01 UTC  CROP  P31 P31_c01.jpg scan_box=1435,1686,1546,1772 size=700x542
2026-12-03 15:11:01 UTC  CROP  P32 P32_c01.jpg scan_box=53,503,355,729 size=700x524 on=page.jpg
2026-12-03 15:12:34 UTC  READINGS  places=28 letters=53 seen_sha256=d51ce827fd7a8c274be53cabe49aea8e2a53cf0db5d8553a8f7ae3a75a69a99c
2026-12-03 15:14:14 UTC  CROP  P23 P23_c01.jpg scan_box=1046,1421,1582,1531 size=700x144 on=G04
2026-12-03 15:14:14 UTC  CROP  P12 P12_c02.jpg scan_box=1026,604,1384,671 size=700x131
2026-12-03 15:14:14 UTC  CROP  P13 P13_c02.jpg scan_box=385,874,746,1077 size=700x394 on=G02
2026-12-03 15:17:22 UTC  CROP  X01 X01_c01.jpg scan_box=951,1424,1441,1522 size=700x140 on=G04
2026-12-03 15:17:35 UTC  APPLY  places=28 changed=19 page_sha256=c5e1c504295129201f41679718c86edce33dc16995f3c89d38915a4a6c86d8be answers_sha256=427851f3916ac6c37e96a9109174f512b60f5640e8d0048f32bae71856644f6a unknown_commands=0
2026-12-03 15:17:36 UTC  DONE  all conditions hold
```
