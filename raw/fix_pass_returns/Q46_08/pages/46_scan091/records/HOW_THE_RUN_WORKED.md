# How the run worked: Q46_08_46_091

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_08_46_091

Page: cote 46, scan 91. Written by tools/done.py from out/progress.log, 2026-12-03 15:09:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:58:08 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=28
2026-12-03 14:59:58 UTC  CROP  P03 P03_c01.jpg scan_box=566,280,714,358 size=700x369
2026-12-03 14:59:58 UTC  CROP  P05 P05_c01.jpg scan_box=1412,484,1593,566 size=700x317
2026-12-03 14:59:58 UTC  CROP  P06 P06_c01.jpg scan_box=1105,564,1228,634 size=700x398
2026-12-03 14:59:58 UTC  CROP  P07 P07_c01.jpg scan_box=375,620,921,698 size=700x100
2026-12-03 14:59:59 UTC  CROP  P08 P08_c01.jpg scan_box=345,778,419,847 size=700x653
2026-12-03 14:59:59 UTC  CROP  P09 P09_c01.jpg scan_box=431,783,542,843 size=700x378
2026-12-03 14:59:59 UTC  CROP  P10 P10_c01.jpg scan_box=1201,776,1294,837 size=700x459
2026-12-03 14:59:59 UTC  CROP  P11 P11_c01.jpg scan_box=583,949,786,1027 size=700x269
2026-12-03 15:00:00 UTC  CROP  P12 P12_c01.jpg scan_box=855,1030,1273,1119 size=700x149
2026-12-03 15:00:00 UTC  CROP  P13 P13_c01.jpg scan_box=348,1137,717,1218 size=700x154
2026-12-03 15:00:00 UTC  CROP  P14 P14_c01.jpg scan_box=669,1237,783,1309 size=700x442
2026-12-03 15:00:00 UTC  CROP  P15 P15_c01.jpg scan_box=515,1448,862,1519 size=700x143
2026-12-03 15:00:01 UTC  CROP  P16 P16_c01.jpg scan_box=793,1564,1006,1644 size=700x263
2026-12-03 15:00:01 UTC  CROP  P17 P17_c01.jpg scan_box=686,1664,805,1722 size=700x341
2026-12-03 15:00:01 UTC  CROP  P20 P20_c01.jpg scan_box=1362,1735,1530,1804 size=700x288
2026-12-03 15:00:01 UTC  CROP  P21 P21_c01.jpg scan_box=671,1830,872,1911 size=700x282
2026-12-03 15:00:01 UTC  CROP  P22 P22_c01.jpg scan_box=1026,1814,1175,1883 size=700x324
2026-12-03 15:00:02 UTC  CROP  P23 P23_c01.jpg scan_box=1228,1813,1512,1881 size=700x168
2026-12-03 15:00:02 UTC  CROP  P24 P24_c01.jpg scan_box=836,1898,1015,1988 size=700x352
2026-12-03 15:00:02 UTC  CROP  P25 P25_c01.jpg scan_box=407,1975,587,2077 size=700x397
2026-12-03 15:00:02 UTC  CROP  P27 P27_c01.jpg scan_box=1301,1960,1611,2046 size=700x194
2026-12-03 15:00:02 UTC  CROP  P28 P28_c01.jpg scan_box=836,2059,941,2126 size=700x447
2026-12-03 15:00:03 UTC  CROP  P29 P29_c01.jpg scan_box=18,527,395,979 size=584x700
2026-12-03 15:00:03 UTC  CROP  P29 P29_c02.jpg scan_box=18,930,402,1374 size=605x700
2026-12-03 15:00:03 UTC  CROP  P29 P29_c03.jpg scan_box=18,1321,380,1803 size=526x700
2026-12-03 15:03:42 UTC  CROP  P07 P07_c02.jpg scan_box=908,614,1485,687 size=700x89
2026-12-03 15:04:15 UTC  READINGS  places=23 letters=46 seen_sha256=51b2097ac6dda18ec50f53b71b5ccc2cce22b45fcfbbc9fccd6bff03ba1fe45a
2026-12-03 15:07:50 UTC  CROP  X01 X01_c01.jpg scan_box=1337,628,1650,729 size=700x226 on=G02
2026-12-03 15:09:20 UTC  APPLY  places=23 changed=13 page_sha256=104516624018f46fa0036757373c48214b3450ba1be76ae4496d6fdba7a11a8e answers_sha256=34f55d1f2db32fb077340d698982d242a97709ae0a260683f91899d254063566 unknown_commands=0
2026-12-03 15:09:50 UTC  APPLY  places=23 changed=14 page_sha256=bc3ec4f293102a4597ad35507e9606b2db6d03649806dad425462381fbd296d9 answers_sha256=189ed5a75448531e491b1c616713a28db99854579da3626656059a7bfa620aa3 unknown_commands=0
2026-12-03 15:09:50 UTC  DONE  all conditions hold
```
