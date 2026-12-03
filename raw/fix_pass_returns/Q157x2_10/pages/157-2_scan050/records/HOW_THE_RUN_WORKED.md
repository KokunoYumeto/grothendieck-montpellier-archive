# How the run worked: Q157x2_10_157-2_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_10_157-2_050

Page: cote 157-2, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 17:20:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:03:43 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=24
2026-12-03 17:04:49 UTC  CROP  P01 P01_c01.jpg scan_box=276,296,393,369 size=700x437
2026-12-03 17:04:50 UTC  CROP  P02 P02_c01.jpg scan_box=617,369,877,443 size=700x199
2026-12-03 17:04:50 UTC  CROP  P04 P04_c01.jpg scan_box=379,1079,501,1158 size=700x453
2026-12-03 17:04:50 UTC  CROP  P05 P05_c01.jpg scan_box=730,1065,844,1134 size=700x424
2026-12-03 17:04:51 UTC  CROP  P06 P06_c01.jpg scan_box=1210,1017,1452,1121 size=700x301
2026-12-03 17:04:51 UTC  CROP  P07 P07_c01.jpg scan_box=816,1169,913,1258 size=700x642
2026-12-03 17:04:51 UTC  CROP  P09 P09_c01.jpg scan_box=530,1361,880,1454 size=700x186
2026-12-03 17:04:52 UTC  CROP  P12 P12_c01.jpg scan_box=898,1515,1069,1599 size=700x344
2026-12-03 17:04:52 UTC  CROP  P13 P13_c01.jpg scan_box=688,1774,771,1860 size=676x700
2026-12-03 17:04:53 UTC  CROP  P14 P14_c01.jpg scan_box=1397,1710,1598,1810 size=700x348
2026-12-03 17:04:53 UTC  CROP  P15 P15_c01.jpg scan_box=636,1833,1276,1931 size=700x107
2026-12-03 17:04:54 UTC  CROP  P16 P16_c01.jpg scan_box=1089,1925,1412,2009 size=700x182
2026-12-03 17:04:54 UTC  CROP  P17 P17_c01.jpg scan_box=1473,1934,1599,2037 size=700x572
2026-12-03 17:04:54 UTC  CROP  P18 P18_c01.jpg scan_box=1035,2040,1208,2127 size=700x352
2026-12-03 17:04:55 UTC  CROP  P19 P19_c01.jpg scan_box=1358,2038,1518,2107 size=700x302
2026-12-03 17:04:55 UTC  CROP  P21 P21_c01.jpg scan_box=1487,2143,1614,2228 size=700x469
2026-12-03 17:04:56 UTC  CROP  P24 P24_c01.jpg scan_box=1013,2260,1115,2344 size=700x576
2026-12-03 17:06:18 UTC  CROP  P08 P08_c01.jpg scan_box=1225,1136,1330,1212 size=700x507
2026-12-03 17:06:18 UTC  CROP  P11 P11_c01.jpg scan_box=1270,1376,1539,1474 size=700x255
2026-12-03 17:06:18 UTC  CROP  P26 P26_c01.jpg scan_box=43,1968,395,2331 size=679x700 on=page.jpg
2026-12-03 17:06:57 UTC  READINGS  places=17 letters=17 seen_sha256=1b2ee93395a6f27889906972b1856e89210a29aeea97fe3b4a362ef133ddd130
2026-12-03 17:08:50 UTC  CROP  X01 X01_c01.jpg scan_box=1199,274,1289,343 size=700x537 on=G01
2026-12-03 17:08:51 UTC  CROP  X02 X02_c01.jpg scan_box=633,1630,832,1728 size=700x345 on=G03
2026-12-03 17:08:51 UTC  CROP  X03 X03_c01.jpg scan_box=325,2227,439,2319 size=700x565 on=G03
2026-12-03 17:09:48 UTC  APPLY  places=17 changed=16 page_sha256=9651bd6f35626ee9fcea79e9ad4490ed557576d05f258d318823aef071d49f41 answers_sha256=304e7aa98e255feaee1d038c83b6dfa0331f66e3efb94a8ce8bd61833a96c40f unknown_commands=0
2026-12-03 17:09:49 UTC  DONE  all conditions hold
2026-12-03 17:20:45 UTC  DONE  all conditions hold
```
