# How the run worked: Q64_23_64_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_23_64_073

Page: cote 64, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:53 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=28
2026-12-03 15:44:25 UTC  CROP  P03 P03_c01.jpg scan_box=1317,187,1667,289 size=700x204
2026-12-03 15:44:26 UTC  CROP  P04 P04_c01.jpg scan_box=410,437,537,525 size=700x485
2026-12-03 15:44:26 UTC  CROP  P05 P05_c01.jpg scan_box=588,407,1012,518 size=700x183
2026-12-03 15:44:26 UTC  CROP  P05 P05_c02.jpg scan_box=1025,400,1404,525 size=700x231
2026-12-03 15:44:26 UTC  CROP  P06 P06_c01.jpg scan_box=442,513,643,624 size=700x387
2026-12-03 15:44:27 UTC  CROP  P07 P07_c01.jpg scan_box=791,496,926,595 size=700x513
2026-12-03 15:44:27 UTC  CROP  P08 P08_c01.jpg scan_box=917,506,1162,611 size=700x300
2026-12-03 15:44:27 UTC  CROP  P09 P09_c01.jpg scan_box=295,650,510,736 size=700x280
2026-12-03 15:44:27 UTC  CROP  P10 P10_c01.jpg scan_box=581,604,828,715 size=700x315
2026-12-03 15:44:28 UTC  CROP  P12 P12_c01.jpg scan_box=406,1036,926,1166 size=700x175 on=G02
2026-12-03 15:44:28 UTC  CROP  P13 P13_c01.jpg scan_box=698,1083,976,1232 size=700x375
2026-12-03 15:44:28 UTC  CROP  P15 P15_c01.jpg scan_box=748,1126,1002,1269 size=700x394
2026-12-03 15:44:28 UTC  CROP  P15 P15_c02.jpg scan_box=997,1100,1326,1258 size=700x336
2026-12-03 15:44:29 UTC  CROP  P16 P16_c01.jpg scan_box=522,1257,744,1367 size=700x347
2026-12-03 15:44:29 UTC  CROP  P17 P17_c01.jpg scan_box=720,1246,921,1369 size=700x428
2026-12-03 15:44:29 UTC  CROP  P18 P18_c01.jpg scan_box=257,1417,440,1515 size=700x375
2026-12-03 15:44:29 UTC  CROP  P19 P19_c01.jpg scan_box=1344,1312,1633,1409 size=700x235
2026-12-03 15:44:29 UTC  CROP  P21 P21_c01.jpg scan_box=390,1703,478,1776 size=700x581
2026-12-03 15:44:30 UTC  CROP  P23 P23_c01.jpg scan_box=403,2001,616,2093 size=700x302
2026-12-03 15:44:30 UTC  CROP  P24 P24_c01.jpg scan_box=668,1969,961,2079 size=700x263
2026-12-03 15:44:30 UTC  CROP  P25 P25_c01.jpg scan_box=263,2111,685,2201 size=700x149
2026-12-03 15:44:30 UTC  CROP  P26 P26_c01.jpg scan_box=743,2076,1075,2171 size=700x200
2026-12-03 15:44:31 UTC  CROP  P27 P27_c01.jpg scan_box=253,2190,444,2305 size=700x421
2026-12-03 15:44:31 UTC  CROP  P29 P29_c01.jpg scan_box=4,443,615,1044 size=700x689 on=G02
2026-12-03 15:48:06 UTC  READINGS  places=22 letters=44 seen_sha256=8474d67b7b0e3406c7cacd46d0a491d9d554ac0aa41827f779aeb8c0b4cea664
2026-12-03 15:52:33 UTC  CROP  P29 P29_c02.jpg scan_box=2,720,425,1047 size=700x541 on=G02
2026-12-03 15:52:33 UTC  CROP  X01 X01_c01.jpg scan_box=593,1087,951,1250 size=700x319 on=G03
2026-12-03 15:56:27 UTC  APPLY  places=22 changed=15 page_sha256=6d955d50ce5be1037fbdb111dd2eafa3137606d78d3deac1fb1b87c188b69704 answers_sha256=aeec6ec4b7c6fdc9c8627aac6e64ce0fb8b63e58481f210fb399a5b0acc34079 unknown_commands=0
2026-12-03 15:56:27 UTC  DONE  all conditions hold
```
