# How the run worked: FIXS06_34_023

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_023

Page: cote 34, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 11:09:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:41:43 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=0
2026-12-01 10:42:11 UTC  CROP  P02 P02_c01.jpg scan_box=1105,56,1379,127 size=700x181
2026-12-01 10:42:11 UTC  CROP  P03 P03_c01.jpg scan_box=653,147,816,220 size=700x313
2026-12-01 10:42:13 UTC  CROP  P04 P04_c01.jpg scan_box=1423,139,1589,217 size=700x329
2026-12-01 10:42:13 UTC  CROP  P06 P06_c01.jpg scan_box=989,230,1199,294 size=700x213
2026-12-01 10:42:14 UTC  CROP  P07 P07_c01.jpg scan_box=1256,229,1383,284 size=700x303
2026-12-01 10:42:15 UTC  CROP  P08 P08_c01.jpg scan_box=1509,310,1634,395 size=700x476
2026-12-01 10:42:16 UTC  CROP  P09 P09_c01.jpg scan_box=903,496,1016,580 size=700x520
2026-12-01 10:42:17 UTC  CROP  P11 P11_c01.jpg scan_box=294,595,1356,682 size=700x57
2026-12-01 10:42:17 UTC  CROP  P12 P12_c01.jpg scan_box=1032,738,1393,817 size=700x153
2026-12-01 10:42:18 UTC  CROP  P13 P13_c01.jpg scan_box=460,1450,1047,1547 size=700x116
2026-12-01 10:42:19 UTC  CROP  P14 P14_c01.jpg scan_box=307,1550,594,1651 size=700x246
2026-12-01 10:42:19 UTC  CROP  P15 P15_c01.jpg scan_box=1164,1656,1458,1710 size=700x129 on=G06
2026-12-01 10:42:19 UTC  CROP  P16 P16_c01.jpg scan_box=568,1697,707,1800 size=700x519
2026-12-01 10:42:21 UTC  CROP  P16 P16_c02.jpg scan_box=814,1698,972,1776 size=700x346
2026-12-01 10:42:22 UTC  CROP  P16 P16_c03.jpg scan_box=1385,1704,1654,1785 size=700x211
2026-12-01 10:42:22 UTC  CROP  P17 P17_c01.jpg scan_box=980,1751,1365,1834 size=700x151 on=G06
2026-12-01 10:42:23 UTC  CROP  P18 P18_c01.jpg scan_box=15,231,219,456 size=635x700 on=G01
2026-12-01 10:42:23 UTC  CROP  P18 P18_c02.jpg scan_box=43,141,291,378 size=700x669 on=G01
2026-12-01 10:43:03 UTC  READINGS  places=18 letters=34 seen_sha256=27b1a89581fe46d241bc0ceeef29f305e8559eab54f0758b3a8cd7cc89ce0eed
2026-12-01 10:43:45 UTC  CROP  P12 P12_c02.jpg scan_box=597,809,726,909 size=700x543 on=G03
2026-12-01 10:43:45 UTC  CROP  P12 P12_c03.jpg scan_box=304,1189,497,1286 size=700x352 on=G04
2026-12-01 10:43:45 UTC  CROP  P12 P12_c04.jpg scan_box=311,683,986,831 size=700x153 on=page.jpg
2026-12-01 10:43:46 UTC  CROP  P17 P17_c02.jpg scan_box=295,1939,960,2126 size=700x197 on=page.jpg
2026-12-01 10:43:46 UTC  CROP  P17 P17_c03.jpg scan_box=933,1928,1643,2126 size=700x195 on=page.jpg
2026-12-01 10:43:46 UTC  CROP  P16 P16_c04.jpg scan_box=1083,1760,1198,1835 size=700x457 on=G06
2026-12-01 10:43:46 UTC  CROP  P18 P18_c03.jpg scan_box=0,110,311,429 size=682x700 on=page.jpg
2026-12-01 10:45:10 UTC  APPLY  places=18 changed=3 page_sha256=83b69534676974514bc93bf29846e6eff11778ae57b5b42b69b28b0acface71f answers_sha256=1743b76289d11c6b67c120804d88ac5d5d2da8aaaa1f0d0c438d953e4b882182 unknown_commands=0
2026-12-01 10:45:11 UTC  DONE  all conditions hold
2026-12-01 11:09:19 UTC  APPLY  places=18 changed=3 page_sha256=83b69534676974514bc93bf29846e6eff11778ae57b5b42b69b28b0acface71f answers_sha256=1743b76289d11c6b67c120804d88ac5d5d2da8aaaa1f0d0c438d953e4b882182 unknown_commands=0
2026-12-01 11:09:20 UTC  DONE  all conditions hold
```
