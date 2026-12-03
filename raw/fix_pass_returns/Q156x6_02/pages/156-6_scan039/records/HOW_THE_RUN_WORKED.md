# How the run worked: Q156x6_02_156-6_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_02_156-6_039

Page: cote 156-6, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 11:54:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:47:35 UTC  PLACES  places=17 pictures=6 his=6 placed_by_map=14
2026-12-03 11:48:56 UTC  CROP  P01 P01_c01.jpg scan_box=743,79,803,144 size=646x700
2026-12-03 11:48:56 UTC  CROP  P03 P03_c01.jpg scan_box=1108,134,1464,213 size=700x155
2026-12-03 11:48:57 UTC  CROP  P05 P05_c01.jpg scan_box=752,468,1058,587 size=700x272
2026-12-03 11:48:57 UTC  CROP  P05 P05_c02.jpg scan_box=1180,600,1601,692 size=700x153
2026-12-03 11:48:57 UTC  CROP  P06 P06_c01.jpg scan_box=856,714,1154,816 size=700x240
2026-12-03 11:48:57 UTC  CROP  P06 P06_c02.jpg scan_box=1302,651,1555,769 size=700x326
2026-12-03 11:48:57 UTC  CROP  P08 P08_c01.jpg scan_box=666,1053,888,1120 size=700x211
2026-12-03 11:48:57 UTC  CROP  P09 P09_c01.jpg scan_box=727,1338,914,1424 size=700x322
2026-12-03 11:48:58 UTC  CROP  P10 P10_c01.jpg scan_box=616,1342,721,1418 size=700x507
2026-12-03 11:48:58 UTC  CROP  P11 P11_c01.jpg scan_box=542,1604,720,1677 size=700x287
2026-12-03 11:48:58 UTC  CROP  P11 P11_c02.jpg scan_box=1126,1565,1402,1674 size=700x276
2026-12-03 11:48:58 UTC  CROP  P12 P12_c01.jpg scan_box=838,1875,1074,1993 size=700x350
2026-12-03 11:48:58 UTC  CROP  P12 P12_c02.jpg scan_box=741,2101,986,2171 size=700x200
2026-12-03 11:48:58 UTC  CROP  P16 P16_c01.jpg scan_box=369,2182,934,2270 size=700x109
2026-12-03 11:48:59 UTC  CROP  P17 P17_c01.jpg scan_box=830,2204,1027,2308 size=700x370
2026-12-03 11:48:59 UTC  CROP  P18 P18_c01.jpg scan_box=15,683,215,907 size=625x700 on=G02
2026-12-03 11:50:08 UTC  READINGS  places=17 letters=33 seen_sha256=1cded818f0c99d31dd9df52042a355cc046c6a2da5068a0bda60565661a8e59e
2026-12-03 11:51:26 UTC  CROP  P11 P11_c03.jpg scan_box=755,1463,1052,1551 size=700x207
2026-12-03 11:51:26 UTC  CROP  P03 P03_c02.jpg scan_box=1299,152,1463,204 size=700x222
2026-12-03 11:51:26 UTC  CROP  P12 P12_c03.jpg scan_box=427,1930,605,2009 size=700x311
2026-12-03 11:51:26 UTC  CROP  P05 P05_c03.jpg scan_box=252,596,763,699 size=700x141
2026-12-03 11:52:32 UTC  CROP  P06 P06_c03.jpg scan_box=1107,782,1673,914 size=700x163
2026-12-03 11:54:49 UTC  APPLY  places=17 changed=6 page_sha256=ef222e12b1279c1cb15c2798cb4f95e9f96eadc4257fb825c7e5614fc150c36e answers_sha256=6f13a55e73ae4d5038953846dcaa6bebea7db39e8f7fb3aa7efa6100cf2ba885 unknown_commands=0
2026-12-03 11:54:49 UTC  DONE  all conditions hold
```
