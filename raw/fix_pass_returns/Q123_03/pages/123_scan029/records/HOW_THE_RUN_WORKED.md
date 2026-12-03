# How the run worked: Q123_03_123_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_03_123_029

Page: cote 123, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:22:46 UTC  PLACES  places=20 pictures=4 his=4 placed_by_map=23
2026-12-03 15:24:30 UTC  CROP  P01 P01_c01.jpg scan_box=117,83,246,143 size=700x326
2026-12-03 15:24:30 UTC  CROP  P02 P02_c01.jpg scan_box=427,31,569,136 size=700x518
2026-12-03 15:24:30 UTC  CROP  P03 P03_c01.jpg scan_box=539,76,713,142 size=700x266
2026-12-03 15:24:31 UTC  CROP  P04 P04_c01.jpg scan_box=602,155,754,216 size=700x281
2026-12-03 15:24:31 UTC  CROP  P05 P05_c01.jpg scan_box=763,203,1102,252 size=700x101
2026-12-03 15:24:31 UTC  CROP  P05 P05_c02.jpg scan_box=1065,226,1352,280 size=700x132
2026-12-03 15:24:31 UTC  CROP  P06 P06_c01.jpg scan_box=93,286,177,337 size=700x425
2026-12-03 15:24:32 UTC  CROP  P07 P07_c01.jpg scan_box=521,274,657,334 size=700x309
2026-12-03 15:24:32 UTC  CROP  P08 P08_c01.jpg scan_box=1137,271,1279,309 size=700x187
2026-12-03 15:24:32 UTC  CROP  P09 P09_c01.jpg scan_box=1377,92,1635,271 size=700x486
2026-12-03 15:24:32 UTC  CROP  P10 P10_c01.jpg scan_box=572,347,855,433 size=700x213
2026-12-03 15:24:33 UTC  CROP  P10 P10_c02.jpg scan_box=1205,652,1598,770 size=700x210
2026-12-03 15:24:33 UTC  CROP  P10 P10_c03.jpg scan_box=566,574,1015,798 size=700x349
2026-12-03 15:24:33 UTC  CROP  P11 P11_c01.jpg scan_box=1263,983,1787,1155 size=700x230
2026-12-03 15:24:33 UTC  CROP  P12 P12_c01.jpg scan_box=644,1199,1009,1420 size=700x424
2026-12-03 15:24:34 UTC  CROP  P14 P14_c01.jpg scan_box=1576,1235,1696,1310 size=700x438
2026-12-03 15:24:34 UTC  CROP  P15 P15_c01.jpg scan_box=1308,1329,1545,1408 size=700x233
2026-12-03 15:24:34 UTC  CROP  P17 P17_c01.jpg scan_box=1314,1381,1637,1469 size=700x191
2026-12-03 15:24:35 UTC  CROP  P18 P18_c01.jpg scan_box=1897,1347,2131,1420 size=700x218
2026-12-03 15:24:35 UTC  CROP  P20 P20_c01.jpg scan_box=1841,1409,1955,1472 size=700x387
2026-12-03 15:24:35 UTC  CROP  P22 P22_c01.jpg scan_box=1757,1544,1886,1598 size=700x293
2026-12-03 15:24:35 UTC  CROP  P23 P23_c01.jpg scan_box=1617,1595,1741,1642 size=700x265
2026-12-03 15:26:02 UTC  CROP  P05 P05_c03.jpg scan_box=645,242,1086,286 size=700x70
2026-12-03 15:26:02 UTC  CROP  P10 P10_c04.jpg scan_box=1397,838,1505,962 size=610x700 on=G03
2026-12-03 15:26:52 UTC  READINGS  places=20 letters=39 seen_sha256=177eeee416e13d10a9aafcbcf0e25e4f841c2bae4d0c5ba3f303dda0517ceb88
2026-12-03 15:29:37 UTC  CROP  P10 P10_c05.jpg scan_box=1051,583,1224,700 size=700x473 on=G03
2026-12-03 15:29:37 UTC  CROP  X02 X02_c01.jpg scan_box=1523,1388,1670,1467 size=700x376 on=G04
2026-12-03 15:31:25 UTC  APPLY  places=20 changed=15 page_sha256=eb2b523af9cf57bba9ab2663db594ef438cf3b04dbcbb46e49b388af306f42ec answers_sha256=6acd93841bd10859a0813eb7b31cedaec13fa41da8a7d52ccaefcfef4b745683 unknown_commands=0
2026-12-03 15:31:25 UTC  DONE  all conditions hold
```
