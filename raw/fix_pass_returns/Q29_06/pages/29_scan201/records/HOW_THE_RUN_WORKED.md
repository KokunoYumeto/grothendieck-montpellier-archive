# How the run worked: Q29_06_29_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_06_29_201

Page: cote 29, scan 201. Written by tools/done.py from out/progress.log, 2026-12-03 08:56:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:52:39 UTC  PLACES  places=13 pictures=4 his=3 placed_by_map=30
2026-12-03 08:53:19 UTC  CROP  P02 P02_c01.jpg scan_box=761,137,1042,230 size=700x232
2026-12-03 08:53:19 UTC  CROP  P02 P02_c02.jpg scan_box=1291,136,1535,223 size=700x250
2026-12-03 08:53:19 UTC  CROP  P02 P02_c03.jpg scan_box=983,43,1263,127 size=700x210
2026-12-03 08:53:19 UTC  CROP  P03 P03_c01.jpg scan_box=254,239,729,328 size=700x131
2026-12-03 08:53:19 UTC  CROP  P07 P07_c01.jpg scan_box=1184,453,1596,546 size=700x158
2026-12-03 08:53:19 UTC  CROP  P10 P10_c01.jpg scan_box=1362,619,1517,705 size=700x388
2026-12-03 08:53:20 UTC  CROP  P11 P11_c01.jpg scan_box=266,794,599,892 size=700x206
2026-12-03 08:53:20 UTC  CROP  P11 P11_c02.jpg scan_box=1241,694,1339,771 size=700x550
2026-12-03 08:53:20 UTC  CROP  P12 P12_c01.jpg scan_box=270,877,707,989 size=700x179
2026-12-03 08:53:20 UTC  CROP  P17 P17_c01.jpg scan_box=1338,976,1625,1065 size=700x217
2026-12-03 08:53:20 UTC  CROP  P19 P19_c01.jpg scan_box=631,1173,1119,1261 size=700x126
2026-12-03 08:53:20 UTC  CROP  P21 P21_c01.jpg scan_box=1053,1250,1414,1342 size=700x178
2026-12-03 08:53:21 UTC  CROP  P25 P25_c01.jpg scan_box=640,1577,772,1649 size=700x382
2026-12-03 08:53:21 UTC  CROP  P26 P26_c01.jpg scan_box=765,1565,903,1639 size=700x375
2026-12-03 08:53:21 UTC  CROP  P22 P22_c01.jpg scan_box=499,1353,771,1460 size=700x275
2026-12-03 08:54:21 UTC  READINGS  places=13 letters=26 seen_sha256=6ec4ebb0bbfe94575c6e99cf8ad1a72d7400d6a90023442040adc97696ec2b3c
2026-12-03 08:55:42 UTC  CROP  P10 P10_c02.jpg scan_box=389,574,456,635 size=700x637
2026-12-03 08:55:42 UTC  CROP  X01 X01_c01.jpg scan_box=282,1696,380,1773 size=700x550 on=G04
2026-12-03 08:56:50 UTC  APPLY  places=13 changed=3 page_sha256=1c637d4b5c8a6bdc2bb7ed14a7040802cffd53c5c0ad7b61d6db779cae313b36 answers_sha256=6507f506f4beb6d1410b94aa885fd9ef6754f037f22bd889ad765c96bae0a45d unknown_commands=0
2026-12-03 08:56:50 UTC  DONE  all conditions hold
```
